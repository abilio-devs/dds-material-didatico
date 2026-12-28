"""Monta as tabelas do help desk na memória e mostra o que o banco aceita e recusa."""
import sqlite3
from pathlib import Path


def abrir():
    """Cria o banco do zero a partir do tabelas.sql."""
    banco = sqlite3.connect(":memory:")
    banco.execute("PRAGMA foreign_keys = ON")
    banco.executescript(Path(__file__).with_name("tabelas.sql").read_text(encoding="utf-8"))
    return banco


def consultar(banco, sql):
    """Mostra o comando e as linhas que ele devolve."""
    print(sql)
    for linha in banco.execute(sql):
        print("  ", linha)


def tentar(banco, sql):
    """Tenta mudar o banco e mostra se ele aceitou."""
    print(sql)
    try:
        banco.execute(sql)
        print("   aceito")
    except sqlite3.IntegrityError as erro:
        print("   RECUSADO:", erro)


if __name__ == "__main__":
    banco = abrir()
    consultar(banco, "SELECT numero, sala, id_usuario FROM chamado")
    consultar(banco, "SELECT chamado.numero, usuario.nome, usuario.setor FROM chamado "
                     "JOIN usuario ON usuario.id_usuario = chamado.id_usuario")
    tentar(banco, "UPDATE chamado SET status = 'fechado' WHERE numero = 42")
    tentar(banco, "UPDATE chamado SET status = 'fechadoo' WHERE numero = 41")
    tentar(banco, "UPDATE chamado SET id_usuario = 9 WHERE numero = 41")
