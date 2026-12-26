"""O banco da central: leituras e alertas que esperam entrega. Pronto."""
import sqlite3

TABELAS = """
CREATE TABLE IF NOT EXISTS leituras (
    id TEXT NOT NULL, partida INTEGER NOT NULL, seq INTEGER NOT NULL, sala TEXT NOT NULL,
    temp_c REAL NOT NULL, qualidade TEXT NOT NULL, medido_em INTEGER, chegou_em INTEGER NOT NULL,
    UNIQUE (id, partida, seq));
CREATE TABLE IF NOT EXISTS saida (
    id INTEGER PRIMARY KEY, sala TEXT NOT NULL, valor TEXT NOT NULL,
    situacao TEXT NOT NULL CHECK (situacao IN ('espera', 'entregue', 'recusado')));
"""


def abrir_banco(caminho="leituras.db"):
    banco = sqlite3.connect(caminho)
    banco.executescript(TABELAS)
    return banco
