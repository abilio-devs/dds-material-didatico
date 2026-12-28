"""Confere as suas respostas da Lista de prática sem mostrar o gabarito (BD6 a BD9).

É o programa do BD6, do BD7 e do BD8 (consultas e views) com duas novidades do BD9:
1. Ele entende o corpo das funções, entre $$ e $$ (lá dentro, o ; não encerra o comando).
2. Ele confere FUNÇÕES, PROCEDURES e TRIGGERS por CASOS DE TESTE, como o pytest do LP12:
   roda o seu CREATE FUNCTION (ou CREATE TRIGGER...) no rascunho e depois chama a função
   com casos conhecidos ("fn_carga(3) tem de dar 'sobrecarregado'") ou faz um UPDATE e
   confere o que o trigger fez. Num exercício de casos, o bloco pode ter vários comandos.

Rode: python conferir_consultas.py respostas.sql
  ou: python conferir_consultas.py respostas.sql --so 6        (só o exercício 6)
  ou: python conferir_consultas.py casa.sql --esperado esperado_casa.json

Como funciona:
1. Dentro de uma transação, o programa cria um esquema de rascunho e monta nele o banco
   do livro (04_criar_tabelas, 05_restricoes, 06_popular, 08_views e os 09_ do BD9).
   O SEU banco não é usado nem muda:
   no fim, tudo é desfeito (ROLLBACK).
2. Para cada exercício do respostas.sql (o bloco que começa com "-- exercício N"), ele roda
   o seu comando no rascunho e compara o resultado com o esperado. O esperado não é a
   resposta: é só a quantidade de linhas e uma ASSINATURA (um hash, como uma impressão
   digital) do resultado certo. Dá para saber se o seu resultado é igual, mas não dá para
   descobrir a resposta a partir da assinatura.
3. O relógio fica congelado no "hoje" do livro (21/12/2026, 12h): CURRENT_DATE e
   CURRENT_TIMESTAMP valem essa data, para o resultado não mudar de um dia para o outro
   (também dentro das funções e dos triggers).
4. Num exercício de casos, cada caso roda num SAVEPOINT próprio, desfeito no fim: um caso
   não atrapalha o outro. O conferidor mostra o primeiro caso que falhou, com o esperado.
"""
import hashlib
import json
import re
import sys
import uuid
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path

import psycopg
from psycopg import sql

PASTA = Path(__file__).parent
MARCADOR = re.compile(r"^--\s*exerc[ií]cio\s+(\w+)", re.IGNORECASE | re.MULTILINE)
ORDENA = re.compile(r"\border\s+by\b", re.IGNORECASE)
CRIA_VIEW = re.compile(r"^CREATE\s+(OR\s+REPLACE\s+)?VIEW\b", re.IGNORECASE)
TRANSACAO = re.compile(r"^(BEGIN|COMMIT|ROLLBACK|START\s+TRANSACTION|END)\b", re.IGNORECASE)


# ---------- ler o arquivo do aluno ----------

def separar_exercicios(texto):
    """Divide o respostas.sql nos blocos "-- exercício N". Devolve {"N": texto do bloco}."""
    blocos = {}
    marcas = list(MARCADOR.finditer(texto))
    for i, marca in enumerate(marcas):
        fim = marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)
        blocos[marca.group(1).lower()] = texto[marca.end():fim]
    return blocos


CIFRAO = re.compile(r"\$[A-Za-z_]*\$")


def comandos(texto):
    """Separa um texto SQL em comandos (pelo ;), respeitando aspas, o corpo entre $$ e $$
    e tirando comentários --.

    BEGIN, COMMIT e ROLLBACK saem: o conferidor já cuida da transação. (O BEGIN de dentro
    de uma função fica, porque está entre $$ e $$.)
    """
    partes, atual, i, aspas = [], [], 0, False
    while i < len(texto):
        letra = texto[i]
        if aspas:
            atual.append(letra)
            if letra == "'":
                aspas = False
        elif letra == "'":
            aspas = True
            atual.append(letra)
        elif letra == "$" and CIFRAO.match(texto, i):
            marca = CIFRAO.match(texto, i).group()
            fim = texto.find(marca, i + len(marca))
            fim = len(texto) if fim == -1 else fim + len(marca)
            atual.append(texto[i:fim])
            i = fim
            continue
        elif texto.startswith("--", i):
            fim = texto.find("\n", i)
            i = len(texto) if fim == -1 else fim
            continue
        elif letra == ";":
            partes.append("".join(atual))
            atual = []
        else:
            atual.append(letra)
        i += 1
    partes.append("".join(atual))
    limpos = [p.strip() for p in partes if p.strip()]
    return [c for c in limpos if not TRANSACAO.match(c)]


def congelar_relogio(comando, hoje):
    """Troca CURRENT_DATE, CURRENT_TIMESTAMP, now() e LOCALTIMESTAMP pelo "hoje" do livro."""
    dia = hoje.split()[0]
    comando = re.sub(r"\bCURRENT_DATE\b", f"DATE '{dia}'", comando, flags=re.IGNORECASE)
    return re.sub(r"\b(CURRENT_TIMESTAMP|LOCALTIMESTAMP|now\(\))",
                  f"TIMESTAMP '{hoje}'", comando, flags=re.IGNORECASE)


# ---------- a assinatura do resultado ----------

def como_texto(valor):
    """Um valor do banco como texto, sempre do mesmo jeito (8 e '8' ficam iguais)."""
    if valor is None:
        return "NULL"
    if isinstance(valor, bool):
        return "true" if valor else "false"
    if isinstance(valor, Decimal):
        return format(valor.normalize(), "f")
    if isinstance(valor, float):
        return format(round(valor, 6), "g")
    if isinstance(valor, timedelta):
        return str(int(valor.total_seconds())) + "s"
    if isinstance(valor, (datetime, date)):
        return valor.isoformat(sep=" ") if isinstance(valor, datetime) else valor.isoformat()
    if isinstance(valor, (dict, list)):
        return json.dumps(valor, sort_keys=True, ensure_ascii=False)
    return str(valor)


def assinatura(linhas, com_ordem=True):
    """O hash das linhas. Sem ordem, as linhas são ordenadas antes (só o conteúdo conta)."""
    textos = ["|".join(como_texto(v) for v in linha) for linha in linhas]
    if not com_ordem:
        textos.sort()
    return hashlib.sha256("\n".join(textos).encode("utf-8")).hexdigest()[:16]


def resumir(linhas, colunas, afetadas=None):
    """O que o conferidor guarda de um resultado: nada que revele a resposta."""
    return {"linhas": len(linhas), "colunas": colunas,
            "assinatura": assinatura(linhas), "sem_ordem": assinatura(linhas, False),
            "afetadas": afetadas}


# ---------- comparar ----------

def julgar(esperado, obtido):
    """Compara o resumo esperado com o obtido. Devolve "certo" ou a dica."""
    if esperado.get("mudanca"):
        if obtido["afetadas"] != esperado["afetadas"]:
            return (f"o seu comando mexeu em {obtido['afetadas']} linha(s), e o esperado é "
                    f"{esperado['afetadas']}: confira o WHERE")
        if esperado.get("retorno") and obtido.get("retorno") != esperado["retorno"]:
            return "o banco mudou o que devia, mas confira o RETURNING (quais colunas ele devolve)"
        if obtido["depois"] != esperado["depois"]:
            return ("mexeu no número certo de linhas, mas o resultado não bate: "
                    "confira o SET ou os valores")
        return "certo"
    if obtido["colunas"] != esperado["colunas"]:
        return (f"confira as colunas: o esperado tem {esperado['colunas']} coluna(s), "
                f"a sua consulta tem {obtido['colunas']}")
    if obtido["linhas"] != esperado["linhas"]:
        return (f"confira o filtro (WHERE, LIMIT): voltaram {obtido['linhas']} linha(s), "
                f"e o esperado é {esperado['linhas']}")
    if obtido["sem_ordem"] != esperado["sem_ordem"]:
        return ("a quantidade de linhas bate, mas o conteúdo não: confira o filtro, "
                "as colunas e a ordem das colunas")
    if esperado.get("ordem") and obtido["assinatura"] != esperado["assinatura"]:
        return "as linhas estão certas, mas fora de ordem: confira o ORDER BY (e o desempate)"
    return "certo"


# ---------- rodar no banco ----------

def montar_rascunho(conexao, montagem, hoje=None):
    """Cria um esquema de rascunho e roda nele os scripts do banco do livro."""
    esquema = "conferencia_" + uuid.uuid4().hex[:8]
    conexao.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(esquema)))
    conexao.execute(sql.SQL("SET LOCAL search_path TO {}").format(sql.Identifier(esquema)))
    for arquivo in montagem:
        for comando in comandos((PASTA / arquivo).read_text(encoding="utf-8")):
            conexao.execute(congelar_relogio(comando, hoje) if hoje else comando)
    return esquema


def rodar_comando(conexao, comando, confere=None, view=None):
    """Roda um comando num SAVEPOINT desfeito no fim e devolve o resumo do resultado.

    Com `view` (um SELECT na view que o exercício pede), o resumo é o do SELECT na view,
    rodado logo depois do comando do aluno, ainda dentro do SAVEPOINT.
    """
    with conexao.transaction(force_rollback=True):
        cursor = conexao.execute(comando)
        if view:
            cursor = conexao.execute(view)
        linhas = cursor.fetchall() if cursor.description else []
        colunas = len(cursor.description) if cursor.description else 0
        resumo = resumir(linhas, colunas, cursor.rowcount)
        if confere:
            depois = conexao.execute(confere).fetchall()
            resumo["depois"] = assinatura(depois)
            resumo["retorno"] = assinatura(linhas) if linhas else None
        return resumo


def resultado_do_caso(conexao, sql_caso):
    """Roda os comandos de um caso e devolve o resultado do último, como texto:
    a primeira linha, com as colunas separadas por | (ou "nenhuma linha")."""
    cursor = None
    for comando in comandos(sql_caso):
        cursor = conexao.execute(comando)
    if cursor is None or not cursor.description:
        return cursor.statusmessage if cursor else ""
    linha = cursor.fetchone()
    return "nenhuma linha" if linha is None else "|".join(como_texto(v) for v in linha)


def conferir_casos(conexao, lista, esperado, hoje):
    """Roda os comandos do aluno e depois cada caso de teste. Devolve "certo" ou a dica."""
    with conexao.transaction(force_rollback=True):
        for comando in lista:
            try:
                conexao.execute(congelar_relogio(comando, hoje))
            except psycopg.Error as erro:
                dica = f" | dica do banco: {erro.diag.message_hint}" if erro.diag.message_hint else ""
                inicio = " ".join(comando.split())[:60]
                return f"ERRO do banco ao criar ({inicio}...): {erro.diag.message_primary}{dica}"
        for numero, caso in enumerate(esperado["casos"], start=1):
            try:
                with conexao.transaction(force_rollback=True):
                    obtido = resultado_do_caso(conexao, congelar_relogio(caso["sql"], hoje))
            except psycopg.Error as erro:
                mensagem = erro.diag.message_primary
                if "erro" in caso and caso["erro"].lower() in mensagem.lower():
                    continue
                if "erro" in caso:
                    return (f"caso {numero}: {caso['sql']} -> o banco recusou, como devia, "
                            f"mas a mensagem devia ter \"{caso['erro']}\" (veio: {mensagem})")
                return f"caso {numero}: {caso['sql']} -> ERRO do banco: {mensagem}"
            if "erro" in caso:
                return (f"caso {numero}: {caso['sql']} -> devia dar erro com "
                        f"\"{caso['erro']}\", mas o banco aceitou (veio: {obtido})")
            if obtido != caso["espera"]:
                return (f"caso {numero}: {caso['sql']} -> veio {obtido}, "
                        f"o esperado é {caso['espera']}")
    return "certo"


def conferir_um(conexao, bloco, esperado, hoje):
    """Confere um exercício. Devolve a mensagem."""
    if bloco is None:
        return "não achei o marcador no arquivo (\"-- exercício N\")"
    lista = comandos(bloco)
    if not lista:
        return "falta fazer"
    if esperado.get("casos"):
        return conferir_casos(conexao, lista, esperado, hoje)
    if len(lista) > 1:
        return f"escreva um comando só (achei {len(lista)}, separados por ;)"
    if esperado.get("view") and not CRIA_VIEW.match(lista[0]):
        return "este exercício pede uma view: comece com CREATE VIEW (ou CREATE OR REPLACE VIEW)"
    try:
        obtido = rodar_comando(conexao, congelar_relogio(lista[0], hoje), esperado.get("confere"),
                               esperado.get("view"))
    except psycopg.errors.UndefinedTable as erro:
        nome = esperado["view"].split()[-1] if esperado.get("view") else None
        if nome and f'"{nome}"' in erro.diag.message_primary:
            return f"não achei a view {nome}: confira o nome no CREATE VIEW"
        return f"ERRO do banco: {erro.diag.message_primary}"
    except psycopg.Error as erro:
        dica = f" | dica do banco: {erro.diag.message_hint}" if erro.diag.message_hint else ""
        return f"ERRO do banco: {erro.diag.message_primary}{dica}"
    mensagem = julgar(esperado, obtido)
    if esperado.get("view"):
        return mensagem
    if mensagem == "certo" and esperado.get("ordem") and not ORDENA.search(lista[0]):
        return ("o resultado bate, mas falta o ORDER BY: sem ele, a ordem das linhas "
                "não é garantida")
    return mensagem


def conferir(conexao, texto, esperados, so=None):
    """Monta o rascunho, confere cada exercício e desfaz tudo. Devolve [(id, mensagem)]."""
    blocos = separar_exercicios(texto)
    resultado = []
    with conexao.transaction(force_rollback=True):
        montar_rascunho(conexao, esperados["montagem"], esperados["hoje"])
        for ident, esperado in esperados["exercicios"].items():
            if so and not re.fullmatch(re.escape(so.lower()) + r"[a-z]?", ident):
                continue
            resultado.append((ident, conferir_um(conexao, blocos.get(ident), esperado,
                                                 esperados["hoje"])))
    return resultado


def resumo(resultado):
    certos = sum(1 for _, mensagem in resultado if mensagem == "certo")
    return f"Resumo: {certos} de {len(resultado)} certo(s)"


if __name__ == "__main__":
    from conectar import conectar

    argumentos = sys.argv[1:]
    opcoes = {"--esperado": "esperado.json", "--so": None}
    for opcao in opcoes:
        if opcao in argumentos:
            posicao = argumentos.index(opcao)
            opcoes[opcao] = argumentos[posicao + 1]
            del argumentos[posicao:posicao + 2]
    arquivo = argumentos[0] if argumentos else "respostas.sql"
    esperados = json.loads((PASTA / opcoes["--esperado"]).read_text(encoding="utf-8"))
    texto = Path(arquivo).read_text(encoding="utf-8")
    print(f"Conferindo {arquivo} (relógio congelado em {esperados['hoje']})")
    with conectar() as conexao:
        resultado = conferir(conexao, texto, esperados, opcoes["--so"])
    for ident, mensagem in resultado:
        print(f"  {ident:>4}: {mensagem}")
    print(resumo(resultado))
