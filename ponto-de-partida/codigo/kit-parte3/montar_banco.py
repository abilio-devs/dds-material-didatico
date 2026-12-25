"""Cria o help desk completo num banco vazio. Rode uma vez: python montar_banco.py"""
import sys
from pathlib import Path

from conectar import conectar

if __name__ == "__main__":
    with conectar() as conexao:
        conexao.autocommit = True
        if conexao.execute("SELECT to_regclass('public.usuario')").fetchone()[0]:
            sys.exit("Este banco já tem a tabela usuario. Nada foi mudado. Use um projeto novo no Neon.")
        conexao.execute(Path(__file__).with_name("helpdesk.sql").read_text(encoding="utf-8"))
        for tabela in ("usuario", "tecnico", "chamado", "andamento"):
            total = conexao.execute(f"SELECT count(*) FROM {tabela}").fetchone()[0]
            print(f"{tabela}: {total}")
