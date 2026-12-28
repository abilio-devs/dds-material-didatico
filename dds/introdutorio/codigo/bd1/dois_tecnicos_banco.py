"""Dois técnicos, um banco: cada um grava só o chamado novo."""
import sqlite3

INSERIR = """
INSERT INTO chamado (descricao, sala, prioridade, prazo)
VALUES (?, ?, ?, ?)
"""


def simular(banco="helpdesk.db"):
    """Ana e Bruno abrem uma conexão cada um e gravam um chamado novo.

    Devolve os números que o banco deu para os dois chamados.
    """
    ana = sqlite3.connect(banco)  # a conexão da Ana
    bruno = sqlite3.connect(banco)  # a conexão do Bruno, ao mesmo tempo

    cursor = ana.execute(INSERIR, ("Mouse da Ana", "204", "baixa", 120))
    ana.commit()
    numero_ana = cursor.lastrowid

    cursor = bruno.execute(INSERIR, ("Projetor do Bruno", "105", "alta", 2))
    bruno.commit()
    numero_bruno = cursor.lastrowid

    ana.close()
    bruno.close()
    return numero_ana, numero_bruno


if __name__ == "__main__":
    numero_ana, numero_bruno = simular()
    conexao = sqlite3.connect("helpdesk.db")
    total = conexao.execute("SELECT COUNT(*) FROM chamado").fetchone()[0]
    print(f"Chamados no banco: {total}")
    print(f"Ana recebeu o nº {numero_ana} e Bruno, o nº {numero_bruno}")
