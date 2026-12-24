"""Cria o banco helpdesk.db a partir do chamados.csv do projeto de Lógica."""
import sqlite3
from pathlib import Path

from arquivo import carregar_fila

CRIAR_TABELA = """
CREATE TABLE chamado (
    numero     INTEGER PRIMARY KEY,
    descricao  TEXT    NOT NULL,
    sala       TEXT    NOT NULL,
    prioridade TEXT    NOT NULL CHECK (prioridade IN ('alta', 'média', 'baixa')),
    prazo      INTEGER NOT NULL CHECK (prazo > 0)
)
"""

INSERIR = """
INSERT INTO chamado (numero, descricao, sala, prioridade, prazo)
VALUES (:numero, :descricao, :sala, :prioridade, :prazo)
"""


def criar_banco(csv="chamados.csv", banco="helpdesk.db"):
    """Cria o banco do zero, copia os chamados do CSV e devolve
    quantos foram gravados e a lista dos recusados, como (numero, motivo)."""
    Path(banco).unlink(missing_ok=True)  # apaga o banco antigo, se existir
    conexao = sqlite3.connect(banco)
    conexao.execute(CRIAR_TABELA)
    gravados = 0
    recusados = []
    for chamado in carregar_fila(csv):
        try:
            conexao.execute(INSERIR, chamado)
            gravados += 1
        except sqlite3.IntegrityError as erro:
            recusados.append((chamado["numero"], str(erro)))
    conexao.commit()
    conexao.close()
    return gravados, recusados


if __name__ == "__main__":
    gravados, recusados = criar_banco()
    print(f"{gravados} chamado(s) gravado(s) em helpdesk.db")
    for numero, motivo in recusados:
        print(f"Recusado: nº {numero} ({motivo})")
