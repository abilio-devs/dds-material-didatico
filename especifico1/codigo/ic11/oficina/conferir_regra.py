"""Passa os dias da dona Neide pelo SEU vigia.py, com a sua regra. Uso, na pasta ic11: python oficina/conferir_regra.py"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from vigia import Vigia  # noqa: E402

PASTA = Path(__file__).parent


def avisos(temperaturas, regra):
    vigia = Vigia(**regra)
    leituras = [{"temp_c": t, "qualidade": "boa", "medido_em": 1000} for t in temperaturas]
    return [vigia.olhar(leitura, 1000) for leitura in leituras].count("abrir")


if __name__ == "__main__":
    regra = json.loads((PASTA / "regra.json").read_text(encoding="utf-8"))
    if regra["seguidas"] < 1 or regra["volta"] >= regra["limite"]:
        sys.exit("Preencha o regra.json: seguidas de 1 para cima, e a volta abaixo do limite")
    erros = 0
    with open(PASTA / "dias.csv", encoding="utf-8", newline="") as arquivo:
        for dia in csv.DictReader(arquivo):
            veio = avisos([float(t) for t in dia["temperaturas"].split()], regra)
            certo = veio == int(dia["avisos"])
            erros += not certo
            print("certo " if certo else "ERRADO", dia["dia"], "" if certo else f"(dona Neide queria {dia['avisos']}, veio {veio})")
    sys.exit(1 if erros else 0)
