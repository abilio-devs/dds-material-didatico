"""Confere a mudança do clube numa pasta à parte. Uso: python provas.py"""
import csv
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from contextlib import closing
from pathlib import Path

AQUI = Path(__file__).parent


def rodar(pasta):
    subprocess.run([sys.executable, "mudar.py"], cwd=pasta, check=True, capture_output=True, timeout=30)


def fichas(pasta):
    with closing(sqlite3.connect(pasta / "clube.db")) as banco:
        return {linha[0]: linha for linha in banco.execute("SELECT ficha, nome, telefone, entrada, centavos, ativo FROM socio")}


def pendencias(pasta):
    with open(pasta / "pendencias.csv", encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))


def provas(pasta):
    rodar(pasta)
    s = fichas(pasta)
    p = pendencias(pasta)
    yield "o acento chegou inteiro", s[2][1] == "Valdemar Conceição"
    yield "o apóstrofo também", s[3][1] == "Eunice D'Ávila"
    yield "98 é 1998, e 26 é 2026", (s[1][3], s[15][3]) == ("1998-03-12", "2026-04-19")
    yield "o dinheiro está em centavos", (s[6][4], s[15][4]) == (2750, 103500)
    yield "quem é isento paga zero", (s[3][4], s[11][4]) == (0, 0)
    yield "a data impossível virou pendência", 7 not in s and "7" in [x["ficha"] for x in p]
    yield "a ficha repetida virou pendência", 10 not in s and [x["ficha"] for x in p].count("10") == 2
    yield "a conta fecha: 15 = 12 + 3", (len(s), len(p)) == (12, 3) and all(x["motivo"].strip() for x in p)
    with closing(sqlite3.connect(pasta / "clube.db")) as banco:
        banco.execute("INSERT INTO socio VALUES (17, 'Nova Pessoa', NULL, '2027-05-20', 3500, 1)")
        banco.commit()
    rodar(pasta)
    yield "rodar de novo não repete nem apaga quem é novo", len(fichas(pasta)) == 13 and 17 in fichas(pasta)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    certas = 0
    with tempfile.TemporaryDirectory() as temporaria:
        for nome in ("mudar.py", "nova.sql", "socios.csv"):
            shutil.copy(AQUI / nome, temporaria)
        try:
            for frase, passou in provas(Path(temporaria)):
                print("passou" if passou else "falhou", frase)
                certas += passou
        except (sqlite3.Error, OSError, KeyError, subprocess.SubprocessError) as erro:
            print("parou aqui:", type(erro).__name__, erro)
            if isinstance(erro, subprocess.CalledProcessError):
                print(erro.stderr.decode("utf-8", "replace"))
    print(certas, "de 9")
