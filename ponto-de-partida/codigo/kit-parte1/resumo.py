"""Lê os chamados do CSV, conta por prioridade e grava o resumo em JSON."""
import csv
import json

from regras import atrasado


def carregar(caminho="chamados.csv"):
    """Devolve a lista de chamados, um dicionário para cada linha do CSV."""
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def resumir(chamados):
    """Conta os chamados de cada prioridade e quantos estão atrasados."""
    resumo = {"total": len(chamados), "alta": 0, "média": 0, "baixa": 0, "atrasados": 0}
    for chamado in chamados:
        resumo[chamado["prioridade"]] += 1
        if atrasado(chamado["prioridade"], int(chamado["horas"])):
            resumo["atrasados"] += 1
    return resumo


if __name__ == "__main__":
    resumo = resumir(carregar())
    with open("resumo.json", "w", encoding="utf-8") as arquivo:
        json.dump(resumo, arquivo, ensure_ascii=False, indent=2)
    print(resumo)
