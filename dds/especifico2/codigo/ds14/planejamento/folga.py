"""Diz se a versão cabe no tempo que resta. Uso: python folga.py plano.json 2   (2 é o número de ciclos)"""
import json
import sys
from pathlib import Path

from confere_plano import espaco

LIMITE = 0.6   # do tempo que existe, no máximo 60% para o que não pode faltar


def soma(trabalhos, valor):
    """Horas previstas dos trabalhos com um valor."""
    return sum(t["horas"] or 0 for t in trabalhos if t["valor"] == valor)


def conferir(plano, ciclos):
    """Devolve (linhas do resumo, problemas)."""
    cabe = espaco(plano["equipe"]) * ciclos
    essencial = soma(plano["trabalhos"], "essencial")
    tudo = essencial + soma(plano["trabalhos"], "importante") + soma(plano["trabalhos"], "desejável")
    linhas = [f"cabem {cabe:.1f} h em {ciclos} ciclos",
              f"essencial: {essencial} h ({essencial / cabe:.0%})",
              f"tudo o que entrou: {tudo} h ({tudo / cabe:.0%})"]
    problemas = []
    if essencial > cabe * LIMITE:
        problemas.append(f"SEM FOLGA: o essencial passa de {LIMITE:.0%} do tempo")
    if tudo > cabe:
        problemas.append(f"NÃO CABE: sobram {tudo - cabe:.1f} h de trabalho")
    if tudo == essencial:
        problemas.append("NADA PARA CORTAR: se algo atrasar, o que sai?")
    return linhas, problemas


def main(arquivo="plano.json", ciclos="2"):
    linhas, problemas = conferir(json.loads(Path(arquivo).read_text(encoding="utf-8")), int(ciclos))
    print("\n".join(linhas + (problemas or ["OK: há folga, e há o que cortar"])))
    sys.exit(1 if problemas else 0)


if __name__ == "__main__":
    main(*sys.argv[1:3])
