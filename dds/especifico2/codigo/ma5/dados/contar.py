"""Lê os chamados do mês e conta. Uso: python contar.py chamados.csv salas.csv"""
import csv
import sys
from collections import Counter
from datetime import datetime

DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def limpar(linhas):
    """Devolve (as que ficam, as que saem com o motivo). Quem atendeu não entra no estudo.

    Os motivos: "repetido", "teste" e "minutos impossíveis"."""
    raise NotImplementedError("escreva no Passo 2")


def metade(valores):
    """O valor do meio, a mediana. Com quantidade par, a média dos dois do meio."""
    raise NotImplementedError("escreva no Passo 3")


def por_aparelho(chamados, aparelhos):
    """Chamados para cada 10 aparelhos, sala por sala, com uma casa."""
    raise NotImplementedError("escreva no Passo 4")


def minutos_por_assunto(chamados):
    """Quanto tempo cada assunto tomou no mês, do maior para o menor."""
    raise NotImplementedError("escreva no Passo 4")


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))


def barras(titulo, pares, unidade=""):
    maior = max(valor for _, valor in pares)
    print(f"\n{titulo}")
    for nome, valor in pares:
        print(f"  {nome:<30}{valor:>7} {unidade} {'█' * round(24 * valor / maior)}")


def main(arquivo_chamados, arquivo_salas):
    chamados, saem = limpar(ler(arquivo_chamados))
    print(f"{len(chamados)} chamados contados. Ficaram de fora {len(saem)}:")
    for numero, motivo in saem:
        print(f"  {numero}: {motivo}")
    aparelhos = {l["sala"]: int(l["aparelhos"]) for l in ler(arquivo_salas)}
    minutos = [c["minutos"] for c in chamados]
    print(f"\nTempo de trabalho: média de {sum(minutos) / len(minutos):.0f} min, metade até {metade(minutos):.0f} min")
    dias = Counter(datetime.fromisoformat(c["aberto_em"]).weekday() for c in chamados)
    barras("Por dia da semana", [(DIAS[d], dias[d]) for d in sorted(dias)])
    barras("Por sala", Counter(c["sala"] for c in chamados).most_common())
    barras("Por sala, para cada 10 aparelhos", sorted(por_aparelho(chamados, aparelhos).items(), key=lambda p: -p[1]))
    barras("Por assunto", Counter(c["assunto"] for c in chamados).most_common())
    barras("Tempo por assunto", minutos_por_assunto(chamados), "min")
    voltam = Counter(c["assunto"] for c in chamados if c["reaberto"] == "sim")
    print("\nReabertos:", ", ".join(f"{a} ({n})" for a, n in voltam.most_common()) or "nenhum")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(*sys.argv[1:3])
