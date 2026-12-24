"""Leva a planilha de chamados para a 1FN: a lista dentro da célula vira linhas.

Rode: python primeira_fn.py
Lê chamados_planilha.csv e grava chamados_1fn.csv.
"""
import csv

from df import carregar

SEPARADOR = ";"  # quem digitou dois patrimônios numa célula usou ;


def separar(linhas, coluna="patrimonio"):
    """Uma linha nova para cada valor da célula. Célula vazia continua vazia."""
    novas = []
    for linha in linhas:
        valores = [v.strip() for v in linha[coluna].split(SEPARADOR)]  # a lista do LP9
        for valor in valores:
            nova = dict(linha)
            nova[coluna] = valor
            novas.append(nova)
    return novas


def gravar(linhas, caminho="chamados_1fn.csv"):
    with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(linhas[0]))
        escritor.writeheader()
        escritor.writerows(linhas)


if __name__ == "__main__":
    linhas = carregar("chamados_planilha.csv")
    novas = separar(linhas)
    gravar(novas)
    print(f"{len(linhas)} linhas na planilha, {len(novas)} linhas em chamados_1fn.csv")
    for numero in ("4", "12"):
        pats = [n["patrimonio"] for n in novas if n["numero"] == numero]
        print(f"  chamado {numero}: {len(pats)} linhas ({', '.join(pats)})")
    vazios = [n["numero"] for n in novas if not n["patrimonio"]]
    print(f"  sem patrimônio: chamados {', '.join(vazios)}")
