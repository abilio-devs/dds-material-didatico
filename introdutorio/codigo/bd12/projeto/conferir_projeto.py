"""Confere a entrega do projeto final do help desk (capítulo BD12): os arquivos e o banco.

Rode, na pasta do SEU repositório (helpdesk-bd), com o .env dela:
    python conferir_projeto.py                 (arquivos + o banco do .env, como está)
    python conferir_projeto.py --do-zero       (também apaga e sobe TUDO de novo pelos
                                                scripts, numa transação DESFEITA no fim)
    python conferir_projeto.py --so-arquivos   (sem banco: só os arquivos)
    python conferir_projeto.py --mongo         (também conta os chamados no MongoDB, BD10)
    python conferir_projeto.py --pasta ../outra-pasta

O que ele confere:
1. Arquivos: README com as seções combinadas, .gitignore com o .env, o .env fora do Git,
   os scripts sql/ do BD4 ao BD12, o diagrama, o modelo, a apresentação e os programas.
2. Banco: as tabelas, as views, as funções, a procedure, os triggers, os perfis, a extensão
   vector, as contagens do livro (80 chamados e vetores, 4641 leituras) e três testes de
   comportamento (o trigger de fechamento, a busca por semelhança, o perfil do técnico),
   todos desfeitos no fim (ROLLBACK): o seu banco não muda.
Com --do-zero, antes do item 2, ele roda o sql/00_apagar_tudo.sql e depois todos os scripts,
na ORDEM abaixo, dentro da mesma transação. Se algum script falhar, ele diz qual e onde.
"""
import argparse
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

# A ordem em que os scripts sobem o banco (o nome sozinho não dá a ordem: 08_views vem
# antes de 08_permissoes, e 12_vetores antes de 12_popular_vetores).
ORDEM = [
    "04_criar_tabelas.sql", "05_restricoes.sql", "06_popular.sql", "07_relatorios.sql",
    "08_views.sql", "08_permissoes.sql",
    "09_funcoes.sql", "09_procedures.sql", "09_triggers.sql", "09_auditoria.sql",
    "11_criar_estacao.sql", "11_popular_estacao.sql",
    "12_vetores.sql", "12_popular_vetores.sql",
]
APAGAR = "00_apagar_tudo.sql"
ESQUEMA_ESTACAO = "estacao"          # os scripts 11_ rodam no esquema da estação (BD11)

SECOES_README = ["o que ele faz", "como subir o banco", "como usar", "como testar",
                 "limitacoes conhecidas", "autoria"]
PROGRAMAS = ["conectar.py", "chamados_bd.py", "etl_chamados.py", "conectar_mongo.py",
             "etl_leituras.py", "vetor_texto.py", "parecidos.py", "requirements.txt",
             ".env.exemplo", "dados/vetores_chamados.csv", "dados/modelo_vetores.json"]

TABELAS = ["usuario", "tecnico", "categoria", "prioridade", "equipamento", "telefone_usuario",
           "chamado", "chamado_equipamento", "chamado_tecnico", "andamento",
           "auditoria_chamado", "chamado_vetor", "estacao.sessao", "estacao.leitura"]
VIEWS = ["vw_fila_abertos", "vw_prazo_estourado", "vw_chamados_por_tecnico",
         "vw_usuario_publico", "vw_contato_usuario"]
FUNCOES = ["fn_classificar_prazo", "fn_horas_aberto", "fn_situacao_chamado",
           "fn_contar_situacao", "fn_registrar_fechamento", "fn_auditar_chamado"]
PROCEDURES = ["fechar_chamado"]
TRIGGERS = ["trg_chamado_fechamento", "trg_chamado_auditoria"]
PERFIS = ["atendente_role", "tecnico_role", "gestor_role"]
CONTAGENS = [("chamado", 80, "pelo menos"), ("chamado_vetor", 80, "pelo menos"),
             ("estacao.leitura", 4641, "exatamente")]


# ---------- 1. arquivos ----------

def simplificar(texto):
    """Minúsculas, sem acento e sem espaço sobrando: 'Limitações  conhecidas' fica igual."""
    sem = unicodedata.normalize("NFKD", texto.lower())
    sem = "".join(letra for letra in sem if not unicodedata.combining(letra))
    return " ".join(sem.split())


def secoes_do_readme(texto):
    """Os títulos de seção (## ...) do README, simplificados."""
    return [simplificar(m.group(1)) for m in re.finditer(r"^##\s+(.+?)\s*$", texto, re.MULTILINE)]


def no_git(pasta, arquivo):
    """True se o arquivo está no Git; None se a pasta não é um repositório (ou não há git)."""
    if not (pasta / ".git").exists():
        return None
    try:
        saida = subprocess.run(["git", "-C", str(pasta), "ls-files", "--", arquivo],
                               capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return bool(saida.stdout.strip())


def conferir_arquivos(pasta):
    """Lista de (ok, mensagem). ok é True, False ou None (só um aviso)."""
    itens = []
    readme = pasta / "README.md"
    if readme.exists():
        achadas = secoes_do_readme(readme.read_text(encoding="utf-8"))
        faltam = [s for s in SECOES_README if not any(a.startswith(s) for a in achadas)]
        itens.append((not faltam, "README.md com as 6 seções" if not faltam
                      else "README.md sem a(s) seção(ões): " + ", ".join(faltam)))
    else:
        itens.append((False, "falta o README.md"))
    gitignore = pasta / ".gitignore"
    linhas = gitignore.read_text(encoding="utf-8").split() if gitignore.exists() else []
    itens.append((".env" in linhas, ".gitignore com a linha .env" if ".env" in linhas
                  else "o .gitignore não tem a linha .env (a senha vai para o GitHub!)"))
    rastreado = no_git(pasta, ".env")
    if rastreado is None:
        itens.append((None, "aviso: a pasta não é um repositório Git (git init, LP3)"))
    else:
        itens.append((not rastreado, ".env fora do Git" if not rastreado
                      else "o .env ESTÁ no Git: git rm --cached .env e troque a senha no Neon"))
    for nome in [APAGAR, *ORDEM]:
        existe = (pasta / "sql" / nome).exists()
        itens.append((existe, f"sql/{nome}" if existe else f"falta o sql/{nome}"))
    figuras = [p for p in (pasta / "docs").glob("*") if p.suffix.lower() in (".png", ".svg")
               and p.stem.lower().startswith("diagrama")] if (pasta / "docs").is_dir() else []
    itens.append((bool(figuras), f"diagrama: docs/{figuras[0].name}" if figuras
                  else "falta o diagrama em docs/ (diagrama_er.png, do BD2)"))
    modelos = [n for n in ("logico.json", "docs/logico.json") if (pasta / n).exists()]
    itens.append((bool(modelos), f"modelo lógico: {modelos[0]}" if modelos
                  else "falta o logico.json (BD3), na raiz ou em docs/"))
    apresentacao = list((pasta / "docs").glob("apresentacao.*")) if (pasta / "docs").is_dir() else []
    itens.append((bool(apresentacao), f"apresentação: docs/{apresentacao[0].name}" if apresentacao
                  else "falta a apresentação (docs/apresentacao.pdf, .pptx ou .md)"))
    for nome in PROGRAMAS:
        existe = (pasta / nome).exists()
        itens.append((existe, nome if existe else f"falta o {nome}"))
    testes = sorted(p.name for p in pasta.glob("test_*.py"))
    itens.append((bool(testes), f"{len(testes)} arquivo(s) de teste (test_*.py)" if testes
                  else "nenhum test_*.py na raiz do repositório"))
    if (pasta / ".env").exists() and ".env" not in linhas:
        itens.append((False, "existe um .env e ele não está no .gitignore"))
    return itens


# ---------- 2. banco ----------

CIFRAO = re.compile(r"\$[A-Za-z_]*\$")
TRANSACAO = re.compile(r"^(BEGIN|COMMIT|ROLLBACK|START\s+TRANSACTION|END)\b", re.IGNORECASE)


def comandos(texto):
    """Separa um script em comandos (pelo ;), respeitando aspas, $$...$$ e comentários --.
    BEGIN/COMMIT saem: quem cuida da transação é este programa (o mesmo do conferidor)."""
    partes, atual, i, aspas = [], [], 0, False
    while i < len(texto):
        letra = texto[i]
        if aspas:
            atual.append(letra)
            aspas = letra != "'"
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


def rodar_script(conexao, caminho):
    """Roda um script, comando por comando. Os 11_ rodam no esquema estacao."""
    import psycopg

    estacao = caminho.name.startswith("11_")
    if estacao:
        conexao.execute(f"CREATE SCHEMA IF NOT EXISTS {ESQUEMA_ESTACAO}")
        conexao.execute(f"SET LOCAL search_path TO {ESQUEMA_ESTACAO}, public")
    try:
        for numero, comando in enumerate(comandos(caminho.read_text(encoding="utf-8")), 1):
            try:
                with conexao.transaction():
                    conexao.execute(comando)
            except psycopg.Error as erro:
                inicio = " ".join(comando.split())[:70]
                raise RuntimeError(f"{caminho.name}, comando {numero} ({inicio}...): "
                                   f"{erro.diag.message_primary}") from None
    finally:
        if estacao:
            conexao.execute("SET LOCAL search_path TO public")


def subir_do_zero(conexao, pasta):
    """Apaga e sobe tudo, na ordem. Devolve a lista de (ok, mensagem)."""
    itens = []
    for nome in [APAGAR, *ORDEM]:
        rodar_script(conexao, pasta / "sql" / nome)
        itens.append((True, f"rodou o sql/{nome}"))
    return itens


def existe(conexao, consulta, *valores):
    return conexao.execute(consulta, valores).fetchone() is not None


def conferir_banco(conexao):
    """Os objetos e os comportamentos do banco. Lista de (ok, mensagem)."""
    itens = []
    for nome in TABELAS:
        esquema, tabela = nome.split(".") if "." in nome else ("public", nome)
        achou = existe(conexao, "SELECT 1 FROM information_schema.tables WHERE table_schema = %s "
                       "AND table_name = %s AND table_type = 'BASE TABLE'", esquema, tabela)
        itens.append((achou, f"tabela {nome}" if achou else f"falta a tabela {nome}"))
    for nome in VIEWS:
        achou = existe(conexao, "SELECT 1 FROM information_schema.views "
                       "WHERE table_schema = 'public' AND table_name = %s", nome)
        itens.append((achou, f"view {nome}" if achou else f"falta a view {nome}"))
    for nome, tipo in [(f, "f") for f in FUNCOES] + [(p, "p") for p in PROCEDURES]:
        achou = existe(conexao, "SELECT 1 FROM pg_proc WHERE proname = %s AND prokind = "
                       f"'{tipo}' AND pronamespace = 'public'::regnamespace", nome)
        palavra = "função" if tipo == "f" else "procedure"
        itens.append((achou, f"{palavra} {nome}" if achou else f"falta a {palavra} {nome}"))
    for nome in TRIGGERS:
        achou = existe(conexao, "SELECT 1 FROM pg_trigger WHERE tgname = %s "
                       "AND tgrelid = 'public.chamado'::regclass", nome)
        itens.append((achou, f"trigger {nome}" if achou else f"falta o trigger {nome}"))
    for nome in PERFIS:
        achou = existe(conexao, "SELECT 1 FROM pg_roles WHERE rolname = %s", nome)
        itens.append((achou, f"perfil {nome}" if achou else f"falta o perfil {nome}"))
    achou = existe(conexao, "SELECT 1 FROM pg_extension WHERE extname = %s", "vector")
    itens.append((achou, "extensão vector" if achou else "falta CREATE EXTENSION vector"))
    if not all(ok for ok, _ in itens):
        return itens                     # sem os objetos, os testes abaixo só dariam erro
    for tabela, numero, modo in CONTAGENS:
        total = conexao.execute(f"SELECT count(*) FROM {tabela}").fetchone()[0]
        ok = total >= numero if modo == "pelo menos" else total == numero
        itens.append((ok, f"{tabela}: {total} linha(s)" + ("" if ok else
                      f" (o esperado é {modo} {numero}: rodou a carga?)")))
    itens.extend(testes_de_comportamento(conexao))
    return itens


def testes_de_comportamento(conexao):
    """Três testes, cada um desfeito no fim (SAVEPOINT com ROLLBACK)."""
    import psycopg

    itens = []
    with conexao.transaction(force_rollback=True):
        aberto = conexao.execute("SELECT numero FROM chamado WHERE status <> 'fechado' "
                                 "ORDER BY numero LIMIT 1").fetchone()
        try:
            conexao.execute("UPDATE chamado SET status = 'fechado', "
                            "data_fechamento = '2000-01-01' WHERE numero = %s", aberto)
            data = conexao.execute("SELECT data_fechamento::date = CURRENT_DATE FROM chamado "
                                   "WHERE numero = %s", aberto).fetchone()[0]
        except psycopg.Error:
            data = False                 # sem o trigger, o CHECK do BD5 recusa a data de 2000
        except TypeError:
            data = False                 # nenhum chamado aberto para testar
        itens.append((data, "o trigger de fechamento grava a data do servidor" if data else
                      "o trigger de fechamento não trocou a data digitada pela do servidor"))
    linhas = conexao.execute(
        "SELECT v.numero_chamado FROM chamado_vetor v WHERE v.numero_chamado <> 44 "
        "ORDER BY v.embedding <=> (SELECT embedding FROM chamado_vetor WHERE numero_chamado = 44) "
        "LIMIT 5").fetchall()
    primeiro = linhas[0][0] if linhas else None
    itens.append((primeiro == 69, "a busca por semelhança acha o 69 para o chamado 44"
                  if primeiro == 69 else f"a busca do chamado 44 deu {primeiro}, e o livro dá 69 "
                  "(os vetores são os do livro?)"))
    try:
        with conexao.transaction(force_rollback=True):
            conexao.execute("SET LOCAL ROLE tecnico_role")
            conexao.execute("SELECT email FROM usuario LIMIT 1")
        itens.append((False, "o tecnico_role consegue ler o e-mail dos usuários (LGPD, BD8)"))
    except psycopg.errors.InsufficientPrivilege:
        itens.append((True, "o tecnico_role não lê o e-mail dos usuários (LGPD)"))
    except psycopg.Error as erro:
        itens.append((False, f"não deu para testar o tecnico_role: {erro.diag.message_primary}"))
    return itens


def conferir_mongo(pasta):
    sys.path.insert(0, str(pasta))
    from conectar_mongo import conectar_mongo

    cliente, banco = conectar_mongo(pasta / ".env")
    with cliente:
        total = banco["chamados"].count_documents({})
    return [(total == 80, f"MongoDB: {total} documento(s) em chamados"
             + ("" if total == 80 else " (o esperado é 80: rode o etl_chamados.py, BD10)"))]


# ---------- relatório ----------

def mostrar(titulo, itens):
    print(titulo)
    for ok, mensagem in itens:
        marca = "  aviso" if ok is None else ("  ok   " if ok else "  FALTA")
        print(f"{marca} {mensagem}")


def main(argumentos=None):
    parser = argparse.ArgumentParser(description="Confere o projeto final do help desk")
    parser.add_argument("--pasta", type=Path, default=Path.cwd())
    parser.add_argument("--do-zero", action="store_true")
    parser.add_argument("--so-arquivos", action="store_true")
    parser.add_argument("--mongo", action="store_true")
    args = parser.parse_args(argumentos)
    pasta = args.pasta.resolve()
    todos = conferir_arquivos(pasta)
    mostrar(f"Arquivos de {pasta.name}/", todos)
    if not args.so_arquivos:
        sys.path.insert(0, str(pasta))
        from conectar import conectar

        with conectar(pasta / ".env") as conexao, conexao.transaction(force_rollback=True):
            subiu = True
            if args.do_zero:
                try:
                    itens = subir_do_zero(conexao, pasta)
                except (RuntimeError, FileNotFoundError) as erro:
                    itens, subiu = [(False, f"o do zero parou: {erro}")], False
                mostrar("Do zero (tudo será desfeito no fim)", itens)
                todos += itens
            if subiu:
                itens = conferir_banco(conexao)
                mostrar("Banco", itens)
                todos += itens
        if args.mongo:
            itens = conferir_mongo(pasta)
            mostrar("MongoDB", itens)
            todos += itens
    certos = sum(1 for ok, _ in todos if ok)
    contados = sum(1 for ok, _ in todos if ok is not None)
    print(f"Resumo: {certos} de {contados} ok" + ("" if certos == contados else
          " — corrija o que está como FALTA e rode de novo"))
    return 0 if certos == contados else 1


if __name__ == "__main__":
    sys.exit(main())
