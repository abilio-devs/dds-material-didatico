"""Confere quem recebe o quê. Uso: python conferir_topicos.py PASTA"""
import csv
import sys
from pathlib import Path

from topicos import serve


def ler(caminho):
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def conferir(filtros, casos):
    problemas = []
    for caso in casos:
        recebe = any(f["quem"] == caso["quem"] and serve(f["filtro"], caso["topico"]) for f in filtros)
        if recebe != (caso["recebe"] == "sim"):
            problemas.append(f"{caso['quem']} {'recebe' if recebe else 'não recebe'} {caso['topico']}, e "
                             f"{'devia' if caso['recebe'] == 'sim' else 'não devia'} ({caso['pedido']})")
    for f in filtros:
        if "#" in f["filtro"][:-1] or any("+" in n and n != "+" for n in f["filtro"].split("/")):
            problemas.append(f"{f['quem']}: {f['filtro']} não é um filtro válido")
        if not f["motivo"].strip():
            problemas.append(f"{f['quem']}, {f['filtro']}: falta o motivo")
    return problemas


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_topicos.py PASTA")
    pasta = Path(sys.argv[1])
    achados = conferir(ler(pasta / "filtros.csv"), ler(pasta / "casos.csv"))
    print("\n".join(achados) if achados else "OK: cada um recebe o que pediu, e nada mais")
    sys.exit(1 if achados else 0)
