"""Confere a triagem da oficina. Precisa do triagem.csv nesta pasta."""
import csv
import sys

TIPOS = {"incidente", "pedido", "duvida", "melhoria", "golpe"}
QUEDA = {"2", "4", "6", "8", "10", "14"}


def provas(t):
    certas = {c: t[c] for c in t if c in QUEDA}
    yield "as 14 mensagens estão na triagem", set(t) == {str(n) for n in range(1, 15)}
    yield "todos os tipos existem", all(l["tipo"] in TIPOS for l in t.values())
    yield "a queda do Mirante é um incidente só", {n for n, l in t.items() if l["junto_com"] == "2"} == QUEDA - {"2"}
    yield "a queda é alta e vai para o Beto", all(l["prioridade"] == "alta" and l["nivel"] == "2" for l in certas.values()) and len(certas) == 6
    yield "ninguém mandou a senha do painel", t["11"]["tipo"] == "golpe"
    yield "dúvida não sobe no poste", all(t[n]["nivel"] == "1" for n in ("1", "7"))
    yield "a sugestão não é defeito", t["5"]["tipo"] == "melhoria"
    yield "a empresa do sinal não foi chamada", all(l["nivel"] != "3" for l in t.values())


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        with open("triagem.csv", encoding="utf-8-sig", newline="") as arquivo:
            triagem = {l["numero"].strip(): {k: (v or "").strip() for k, v in l.items()} for l in csv.DictReader(arquivo, delimiter=";")}
        certas = 0
        for nome, passou in provas(triagem):
            certas += bool(passou)
            print("ok    " if passou else "FALTA ", nome)
        print(f"\n{certas} de 8")
    except FileNotFoundError:
        print("FALTA  o triagem.csv ainda não existe nesta pasta")
    except KeyError as erro:
        print("FALTA  a mensagem ou a coluna", erro)
