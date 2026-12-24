"""Confere a Lista de prática do capítulo BD1. Rode: python conferir.py"""
import sqlite3
from pathlib import Path

import filtro_python

CASOS = [("prioridade", "alta"), ("prioridade", "média"),
         ("prioridade", "baixa"), ("sala", "Lab 3"), ("sala", "Sala 204")]


def fila_do_banco(conexao):
    """Lê todos os chamados do banco como uma lista de dicionários."""
    conexao.row_factory = sqlite3.Row
    return [dict(linha) for linha in conexao.execute("SELECT * FROM chamado")]


def conferir(banco="helpdesk.db"):
    """Devolve a lista de mensagens: cada uma começa com OK ou FALTA."""
    if not Path(banco).exists():
        return ["FALTA: rode python criar_banco.py (o helpdesk.db não existe)"]
    conexao = sqlite3.connect(banco)
    fila = fila_do_banco(conexao)
    mensagens = []
    numeros = {chamado["numero"] for chamado in fila}
    if {1, 7, 11, 20, 23} <= numeros and 21 not in numeros:
        mensagens.append("OK: o banco tem os chamados do CSV, sem o nº 21")
    else:
        mensagens.append("FALTA: rode de novo python criar_banco.py")
    for campo, valor in CASOS:
        comando = f"SELECT COUNT(*) FROM chamado WHERE {campo} = ?"
        esperado = conexao.execute(comando, (valor,)).fetchone()[0]
        obtido = len(filtro_python.filtrar(fila, campo, valor))
        situacao = "OK" if obtido == esperado else "FALTA"
        mensagens.append(f"{situacao}: filtrar {campo} = {valor!r}: "
                         f"Python {obtido}, banco {esperado}")
        if not hasattr(filtro_python, "contar"):
            continue
        obtido = filtro_python.contar(fila, campo, valor)
        situacao = "OK" if obtido == esperado else "FALTA"
        mensagens.append(f"{situacao}: contar {campo} = {valor!r}: "
                         f"Python {obtido}, banco {esperado}")
    if not hasattr(filtro_python, "contar"):
        mensagens.append("FALTA: escreva a função contar no filtro_python.py")
    conexao.close()
    return mensagens


if __name__ == "__main__":
    for mensagem in conferir():
        print(mensagem)
