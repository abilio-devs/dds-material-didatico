"""Confere a oficina. Precisa do decisao.csv e do RECUPERAR.md nesta pasta.

decisao.csv: peca;quando;para;motivo     quando = hoje, semana, mes ou nada
RECUPERAR.md: a primeira linha é só o nome da cópia escolhida."""
import csv
import sys


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        return {l["peca"].strip(): {k: (v or "").strip().lower() for k, v in l.items()} for l in csv.DictReader(arquivo, delimiter=";")}


def provas(pecas, d, recuperar):
    linhas = [l.strip() for l in recuperar.splitlines() if l.strip()] or [""]
    texto = recuperar.lower()
    yield "as 6 peças têm decisão, com um motivo de verdade", set(d) == set(pecas) and all(len(l["motivo"]) >= 10 for l in d.values())
    yield "a agenda é trocada hoje, pela versão corrigida", (d["agenda-web"]["quando"], d["agenda-web"]["para"]) == ("hoje", "3.2.4")
    yield "o aviso das fotos não vale para a versão da casa", d["fotos"]["quando"] in ("nada", "mes")
    yield "o recibo espera um ensaio, e não o mês inteiro", (d["recibo-pdf"]["quando"], d["recibo-pdf"]["para"]) == ("semana", "5.0.0")
    yield "o banco não fica para o mês", d["banco"]["quando"] in ("hoje", "semana") and d["banco"]["para"] == "16.9"
    yield "o que não corre perigo não passa na frente", all(d[p]["quando"] in ("mes", "nada") for p in ("formatador", "lembrete"))
    yield "a cópia escolhida é a mais nova que presta", linhas[0] == "copia-09.json"
    yield "o RECUPERAR.md diz o que se perdeu e onde a cópia abre", len(texto) >= 200 and "perd" in texto and ("novo" in texto or "separado" in texto)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        with open("RECUPERAR.md", encoding="utf-8") as arquivo:
            recuperar = arquivo.read()
        certas = 0
        for nome, passou in provas(ler("pecas.csv"), ler("decisao.csv"), recuperar):
            certas += bool(passou)
            print("ok    " if passou else "FALTA ", nome)
        print(f"\n{certas} de 8")
    except FileNotFoundError as erro:
        print("FALTA  o arquivo", erro.filename)
    except KeyError as erro:
        print("FALTA  a peça ou a coluna", erro)
