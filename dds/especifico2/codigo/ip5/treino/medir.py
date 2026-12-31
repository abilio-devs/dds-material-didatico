"""Resume a folha de observação. Uso: python medir.py observacao.csv"""
import csv
import sys
from statistics import median


def resumir(linhas):
    """Para cada momento e tarefa: quantas pessoas, quantas concluíram sem ajuda e o tempo do meio."""
    grupos = {}
    for linha in linhas:
        grupos.setdefault((linha["momento"], linha["tarefa"]), []).append(linha)
    resumo = []
    for (momento, tarefa), grupo in grupos.items():
        sozinhas = sum(1 for g in grupo if g["concluiu"] == "sim" and g["ajudas"] == "0")
        minutos = median(float(g["minutos"].replace(",", ".")) for g in grupo)
        resumo.append((momento, tarefa, len(grupo), sozinhas, minutos))
    return resumo


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as arquivo:
        for momento, tarefa, pessoas, sozinhas, minutos in resumir(csv.DictReader(arquivo, delimiter=";")):
            print(f"{momento:7} {tarefa:22} sozinhas: {sozinhas} de {pessoas}   tempo do meio: {minutos:.1f} min".replace(".", ","))
