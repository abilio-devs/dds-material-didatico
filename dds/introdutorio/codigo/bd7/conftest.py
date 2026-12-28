"""Preparação dos testes do BD7 (o pytest lê este arquivo sozinho).

A fixture `conexao` abre uma transação, cria um esquema de rascunho, monta nele o banco
do livro (04_criar_tabelas, 05_restricoes, 06_popular) e desfaz TUDO no fim do teste.
O seu banco não muda. A string de conexão vem do .env (ou da variável BD7_TESTE_URL).
Sem banco, os testes que pedem `conexao` são pulados.
"""
import os

import psycopg
import pytest

import conectar
import conferir_consultas as cc

MONTAGEM = ["sql/04_criar_tabelas.sql", "sql/05_restricoes.sql", "sql/06_popular.sql"]


def url_de_teste():
    if os.environ.get("BD7_TESTE_URL"):
        return os.environ["BD7_TESTE_URL"]
    try:
        return conectar.ler_env()["DATABASE_URL"]
    except (FileNotFoundError, KeyError):
        return None


@pytest.fixture
def conexao():
    url = url_de_teste()
    if url is None:
        pytest.skip("sem banco: crie o .env (veja o .env.exemplo)")
    try:
        con = psycopg.connect(url, connect_timeout=10)
    except psycopg.OperationalError as erro:
        pytest.skip(f"não conectou no banco: {erro}")
    with con, con.transaction(force_rollback=True):
        cc.montar_rascunho(con, MONTAGEM)
        yield con
