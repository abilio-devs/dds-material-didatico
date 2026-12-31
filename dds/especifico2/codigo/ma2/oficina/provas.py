"""Confere o plano da oficina. Precisa do plano.csv nesta pasta."""
import csv
import sys


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        return {l["numero"].strip(): {k: (v or "").strip() for k, v in l.items()} for l in csv.DictReader(arquivo, delimiter=";")}


def provas(d, p):
    mes = [n for n in p if p[n]["quando"] == "mes"]
    yield "as 9 demandas estão no plano", set(p) == set(d)
    yield "os dois defeitos são corretivas", p["1"]["tipo"] == p["5"]["tipo"] == "corretiva"
    yield "a regra da prefeitura é adaptativa e cabe no mês", (p["2"]["tipo"], p["2"]["quando"]) == ("adaptativa", "mes")
    yield "o filtro e a cópia são preventivas", p["4"]["tipo"] == p["7"]["tipo"] == "preventiva"
    yield "o que ninguém pediu entrou no mês", {"4", "7"} <= set(mes)
    yield "o mês cabe em 14 horas", 0 < sum(int(d[n]["horas"]) for n in mes) <= 14
    yield "nada passa na frente do que precisa vir antes", all(p[d[n]["depende_de"]]["quando"] == "mes" for n in p if d[n]["depende_de"] and p[n]["quando"] != "nao")
    yield "todo não tem motivo", all(len(l["motivo"]) >= 10 for l in p.values())


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        certas = 0
        for nome, passou in provas(ler("demandas.csv"), ler("plano.csv")):
            certas += bool(passou)
            print("ok    " if passou else "FALTA ", nome)
        print(f"\n{certas} de 8")
    except FileNotFoundError as erro:
        print("FALTA  o arquivo", erro.filename)
    except KeyError as erro:
        print("FALTA  a demanda ou a coluna", erro)
