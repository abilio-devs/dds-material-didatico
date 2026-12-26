"""O que pode dar errado, em ordem de cuidado. Uso: python risco.py falhas.csv"""
import csv
import sys


def nota(falha):
    """Gravidade x frequência x dificuldade de perceber. Cada uma vai de 1 a 5."""
    return 0


def ordenar(falhas):
    """Primeiro as de gravidade 5, tenham a nota que tiverem. Dentro de cada grupo, da maior nota para a menor."""
    return falhas


def faltando(falhas):
    """Pronta. Nomes das falhas sem as três notas de 1 a 5 ou sem resposta."""
    return [f["falha"] for f in falhas
            if any(f[campo] not in set("12345") for campo in ("gravidade", "frequencia", "perceber")) or not f["resposta"].strip()]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python risco.py falhas.csv")
    with open(sys.argv[1], encoding="utf-8", newline="") as arquivo:
        lista = list(csv.DictReader(arquivo))
    if faltando(lista):
        sys.exit("Complete: " + "; ".join(faltando(lista)))
    for f in ordenar(lista):
        print(f"{nota(f):>4}  {'GRAVE ' if f['gravidade'] == '5' else '      '}{f['falha']}: {f['resposta']}")
