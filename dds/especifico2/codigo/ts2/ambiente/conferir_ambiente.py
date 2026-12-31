"""Diz se o ambiente está pronto para começar o teste. Uso: python conferir_ambiente.py"""
import csv
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ENDERECO = "http://localhost:8080/api/chamados"


def esperados(chamados):
    """O que deve estar no sistema: número, sala, prioridade e situação, em ordem."""
    return sorted((int(c["numero"]), c["sala"], c["prioridade"], c["situacao"]) for c in chamados)


def ao_abrir_a_fila(chamado):
    """Só de listar, a 1.0 fecha o que está resolvido há mais de 72 horas. Conferir já é usar."""
    passou = chamado["situacao"] == "RESOLVIDO" and int(chamado["horas_resolvido"] or 0) >= 72
    return {**chamado, "situacao": "FECHADO"} if passou else chamado


def main():
    with Path("dados.csv").open(encoding="utf-8-sig", newline="") as aberto:
        planejado = esperados(map(ao_abrir_a_fila, csv.DictReader(aberto, delimiter=";")))
    comeco = time.perf_counter()
    try:
        with urllib.request.urlopen(ENDERECO, timeout=15) as resposta:
            no_ar = esperados(json.load(resposta))
    except urllib.error.HTTPError as erro:
        print(f"NÃO: o sistema respondeu {erro.code}. 503 é o banco; outro número, os dados")
        return 1
    except OSError:
        print(f"NÃO: ninguém respondeu em {ENDERECO}. O help desk está ligado?")
        return 1
    print(f"respondeu em {time.perf_counter() - comeco:.2f} s, com {len(no_ar)} chamados")
    for chamado in planejado:
        if chamado not in no_ar:
            print("  falta ou mudou:", *chamado)
    for chamado in no_ar:
        if chamado not in planejado:
            print("  sobrando:", *chamado)
    if planejado != no_ar:
        print("NÃO: os dados não são os combinados. Rode o preparar.sql no banco de teste")
        return 1
    print("PRONTO: pode começar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
