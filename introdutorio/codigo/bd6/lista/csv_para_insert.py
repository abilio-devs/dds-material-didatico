"""EXERCÍCIO 16 da Lista do BD6. Complete as três funções.

Lê os chamados do balcão (CSV) e escreve UM comando INSERT com todos eles.

Rode: python csv_para_insert.py balcao.csv
Depois copie a saída para o DBeaver e rode: o banco responde INSERT 0 5.
"""
import csv
import sys


def texto_sql(valor):
    """Um texto do Python como texto do SQL: aspas simples por fora, aspas de dentro dobradas."""
    # Complete: aspas simples em volta; cada aspa simples de dentro vira duas ('').


def valores(chamado):
    """Um dicionário do CSV vira os parênteses de uma linha do VALUES."""
    # Complete: "(descricao, sala, prioridade, id_usuario)", textos com texto_sql,
    # o id_usuario como número (sem aspas).


def comando_insert(chamados):
    """A lista de dicionários vira um INSERT com várias linhas e RETURNING numero."""
    # Complete: "INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario) VALUES",
    # as linhas de valores() separadas por vírgula e, no fim, "RETURNING numero;".
    # Lista vazia: devolva None (não existe INSERT sem nenhuma linha).


def ler_csv(caminho):
    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


if __name__ == "__main__":
    print(comando_insert(ler_csv(sys.argv[1] if len(sys.argv) > 1 else "balcao.csv")))
