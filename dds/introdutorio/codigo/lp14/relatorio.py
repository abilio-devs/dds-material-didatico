"""Relatórios da fila de chamados."""
import json

from regras import PRAZOS


def resumo_por_prioridade(fila):
    """Devolve um dicionário com quantos chamados há em cada prioridade.

    Toda prioridade aparece no resultado, mesmo com zero chamados.
    """
    resumo = {}
    for prioridade in PRAZOS:
        resumo[prioridade] = 0
    for chamado in fila:
        resumo[chamado["prioridade"]] += 1
    return resumo


def exportar_json(fila, caminho="chamados.json"):
    """Grava a fila num arquivo JSON e devolve quantos chamados gravou."""
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(list(fila), arquivo, ensure_ascii=False, indent=2)
    return len(fila)
