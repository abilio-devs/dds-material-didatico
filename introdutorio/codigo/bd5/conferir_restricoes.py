"""Confere se o banco RECUSA os dados errados e ACEITA os certos.

Rode: python conferir_restricoes.py provas/helpdesk.json
  ou: python conferir_restricoes.py provas/estacao.json --esquema estacao
  ou: python conferir_restricoes.py provas/helpdesk.json --regras   (lista também as regras)

Cada prova do JSON é um comando que tenta gravar alguma coisa. O programa roda tudo
dentro de uma transação e, no fim, desfaz (ROLLBACK): o seu banco não muda.
Cada linha começa com OK (o banco fez o que devia) ou FALTA (o banco aceitou um dado
errado, recusou um certo ou recusou pelo motivo errado).
"""
import json
import sys

import psycopg
from psycopg import sql

# Código de erro do PostgreSQL (SQLSTATE) -> o tipo de recusa, com o nome do livro.
TIPOS = {
    "23514": "check",       # check_violation
    "23505": "unique",      # unique_violation
    "23503": "fk",          # foreign_key_violation
    "23502": "not null",    # not_null_violation
    "22P02": "json",        # invalid_text_representation (JSON mal escrito, número inválido)
    "22001": "tamanho",     # string_data_right_truncation (texto maior que o VARCHAR)
    "22003": "tamanho",     # numeric_value_out_of_range (número maior que o NUMERIC)
    "42703": "coluna",      # undefined_column: a coluna nem existe
    "42P01": "tabela",      # undefined_table: a tabela nem existe
}
NOMES = {"check": "CHECK", "unique": "UNIQUE", "fk": "FK", "not null": "NOT NULL",
         "json": "JSON inválido", "tamanho": "tamanho do tipo", "coluna": "coluna inexistente",
         "tabela": "tabela inexistente"}

SQL_REGRAS = """
SELECT c.relname, con.conname, con.contype, pg_get_constraintdef(con.oid)
FROM pg_constraint AS con
JOIN pg_class AS c ON c.oid = con.conrelid
JOIN pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname = %s AND con.contype IN ('c', 'u', 'f')
ORDER BY c.relname, con.contype, con.conname
"""
LETRA = {"c": "CHECK", "u": "UNIQUE", "f": "FK"}


def carregar(caminho):
    """Lê o arquivo de provas (JSON)."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def tipo_do_erro(sqlstate):
    """Traduz o código do erro do PostgreSQL para o tipo de recusa ('check', 'fk'...)."""
    return TIPOS.get(sqlstate, "outro")


def julgar(prova, obtido, restricao=None, valor=None):
    """Compara o que a prova esperava com o que o banco fez. Devolve a mensagem.

    obtido: 'aceita' ou o tipo do erro ('check', 'unique'...).
    restricao: o nome da regra que recusou (vem do banco), se houver. Se a prova
    tiver "restricao", a recusa só vale se vier dessa regra.
    valor: o resultado da consulta 'confere', se a prova tiver uma.
    """
    descricao, espera = prova["descricao"], prova["espera"]
    nome = f" ({restricao})" if restricao else ""
    if obtido in ("coluna", "tabela"):
        return (f"FALTA: {descricao}: {NOMES[obtido]}. Rodou a migração? "
                "Confira o nome da tabela e da coluna")
    if espera == "aceita":
        if obtido != "aceita":
            return f"FALTA: {descricao}: era para o banco aceitar, e ele recusou por {NOMES.get(obtido, obtido)}{nome}"
        if "resultado" in prova and valor != prova["resultado"]:
            return (f"FALTA: {descricao}: o banco aceitou, mas a conferência deu {valor} "
                    f"e devia dar {prova['resultado']}")
        return f"OK: {descricao}: o banco aceitou"
    if obtido == "aceita":
        return f"FALTA: {descricao}: o banco ACEITOU. Falta a regra de {NOMES.get(espera, espera)}"
    if obtido != espera:
        return (f"FALTA: {descricao}: o banco recusou, mas por {NOMES.get(obtido, obtido)}{nome}, "
                f"e não por {NOMES.get(espera, espera)}")
    if prova.get("restricao") and restricao != prova["restricao"]:
        return (f"FALTA: {descricao}: o banco recusou, mas pela regra {restricao}, "
                f"e não pela {prova['restricao']}. Confira o ON DELETE")
    return f"OK: {descricao}: o banco recusou{nome}"


def como_lista(comandos):
    return comandos if isinstance(comandos, list) else [comandos]


def rodar_prova(conexao, prova):
    """Roda uma prova num SAVEPOINT (desfeito no fim) e devolve a mensagem."""
    try:
        with conexao.transaction(force_rollback=True):
            for comando in como_lista(prova["sql"]):
                conexao.execute(comando)
            valor = None
            if "confere" in prova:
                valor = conexao.execute(prova["confere"]).fetchone()[0]
            return julgar(prova, "aceita", valor=valor)
    except psycopg.Error as erro:
        return julgar(prova, tipo_do_erro(erro.sqlstate), erro.diag.constraint_name)


def conferir(conexao, provas, esquema="public"):
    """Roda o preparo e todas as provas numa transação que é desfeita no fim."""
    mensagens = []
    with conexao.transaction(force_rollback=True):
        conexao.execute(sql.SQL("SET LOCAL search_path TO {}").format(sql.Identifier(esquema)))
        for comando in provas.get("preparo", []):
            try:
                with conexao.transaction():
                    conexao.execute(comando)
            except psycopg.Error as erro:
                mensagens.append(f"ATENÇÃO: o preparo falhou ({erro.diag.message_primary}): "
                                 "algumas provas podem dar FALTA por isso")
        for prova in provas["provas"]:
            mensagens.append(rodar_prova(conexao, prova))
    return mensagens


def resumo(mensagens):
    ok = sum(1 for m in mensagens if m.startswith("OK"))
    falta = sum(1 for m in mensagens if m.startswith("FALTA"))
    return f"Resumo: {ok + falta} prova(s), {ok} OK, {falta} FALTA"


def regras(conexao, esquema="public"):
    """As regras CHECK, UNIQUE e FK do esquema, como o banco descreve."""
    linhas = []
    for tabela, nome, tipo, definicao in conexao.execute(SQL_REGRAS, (esquema,)):
        linhas.append(f"{tabela:20} {LETRA[tipo]:6} {nome}: {definicao}")
    return linhas


if __name__ == "__main__":
    from conectar import conectar

    argumentos = sys.argv[1:]
    esquema = "public"
    if "--esquema" in argumentos:
        posicao = argumentos.index("--esquema")
        esquema = argumentos[posicao + 1]
        del argumentos[posicao:posicao + 2]
    mostrar_regras = "--regras" in argumentos
    if mostrar_regras:
        argumentos.remove("--regras")
    provas = carregar(argumentos[0] if argumentos else "provas/helpdesk.json")
    with conectar() as conexao:
        mensagens = conferir(conexao, provas, esquema)
        for mensagem in mensagens:
            print(mensagem)
        print(resumo(mensagens))
        if mostrar_regras:
            print(f"Regras no esquema {esquema}:")
            for linha in regras(conexao, esquema):
                print("  " + linha)
