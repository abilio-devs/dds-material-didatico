"""Leitura e gravação da fila de chamados em arquivo CSV."""
import csv
from pathlib import Path

CAMPOS = ["numero", "descricao", "sala", "prioridade", "prazo"]


def carregar_fila(caminho="chamados.csv"):
    """Lê o arquivo CSV e devolve a lista de chamados.

    Se o arquivo ainda não existe, devolve uma lista vazia.
    """
    fila = []
    if Path(caminho).exists():
        with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
            for linha in csv.DictReader(arquivo):
                linha["numero"] = int(linha["numero"])
                linha["prazo"] = int(linha["prazo"])
                fila.append(linha)
    return fila


def salvar_fila(fila, caminho="chamados.csv"):
    """Grava a lista de chamados inteira no arquivo CSV."""
    with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(fila)
