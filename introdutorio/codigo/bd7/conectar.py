"""Conecta no PostgreSQL usando a string de conexão guardada no .env (nunca no código).

Rode: python conectar.py
O .env fica na mesma pasta, com uma linha assim (veja o .env.exemplo):
DATABASE_URL=postgresql://usuario:senha@servidor/banco?sslmode=require
"""
import re
import sys
from pathlib import Path

import psycopg

PASTA = Path(__file__).parent


def ler_env(caminho=PASTA / ".env"):
    """Lê um arquivo .env (CHAVE=valor por linha) e devolve um dicionário.

    Linhas vazias e linhas que começam com # são ignoradas; aspas em volta do valor saem.
    """
    valores = {}
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha or linha.startswith("#") or "=" not in linha:
                continue
            chave, valor = linha.split("=", 1)
            valores[chave.strip()] = valor.strip().strip('"').strip("'")
    return valores


def esconder_senha(url):
    """Troca a senha da string de conexão por ****, para poder mostrar na tela."""
    return re.sub(r"(://[^:/@]+:)[^@]*@", r"\1****@", url)


def conectar(caminho=PASTA / ".env"):
    """Abre a conexão com o banco do DATABASE_URL do .env."""
    try:
        url = ler_env(caminho)["DATABASE_URL"]
    except FileNotFoundError:
        sys.exit("Não achei o .env. Copie o .env.exemplo para .env e cole a sua string do Neon.")
    except KeyError:
        sys.exit("O .env não tem a linha DATABASE_URL=...")
    return psycopg.connect(url, connect_timeout=15)


if __name__ == "__main__":
    print("Conectando em", esconder_senha(ler_env().get("DATABASE_URL", "?")))
    with conectar() as conexao:
        banco, usuario, versao = conexao.execute(
            "SELECT current_database(), current_user, version()").fetchone()
        ssl = conexao.execute(
            "SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()").fetchone()[0]
        print(f"Banco: {banco} | usuário: {usuario} | SSL: {'sim' if ssl else 'NÃO'}")
        print(versao.split(",")[0])
