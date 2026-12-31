"""Confere a lista de trabalhos e o primeiro ciclo. Uso: python confere_plano.py [plano.json]"""
import json
import sys
from pathlib import Path

VALORES = ("essencial", "importante", "desejável", "fora")
MAIOR = 8   # horas: acima disso, o trabalho precisa ser dividido


def espaco(equipe):
    """Horas estimadas que cabem num ciclo, já com o desconto do fator."""
    return len(equipe["pessoas"]) * equipe["horas_por_pessoa"] / equipe["fator"]


def da_lista(trabalhos):
    """Problemas de cada trabalho, estando ou não no ciclo."""
    por_id = {t["id"]: t for t in trabalhos}
    problemas = []
    if len(por_id) < len(trabalhos):
        problemas.append("REPETIDO: dois trabalhos têm o mesmo id")
    for t in trabalhos:
        if t["valor"] not in VALORES:
            problemas.append(f"FALTA: {t['id']}: valor deve ser um destes: {', '.join(VALORES)}")
        elif t["valor"] == "fora":
            if not t["nota"]:
                problemas.append(f"FALTA: {t['id']} ficou fora: escreva o motivo na nota")
            continue
        if not t["horas"]:
            problemas.append(f"FALTA: {t['id']}: estimativa em horas")
        elif t["horas"] > MAIOR:
            problemas.append(f"DIVIDA: {t['id']}: {t['horas']} horas num trabalho só")
        for outro in t["depende"]:
            if outro not in por_id:
                problemas.append(f"NÃO EXISTE: {t['id']} depende de {outro}")
            elif por_id[outro]["valor"] == "fora":
                problemas.append(f"PRESO: {t['id']} depende de {outro}, que ficou fora")
    return problemas


def do_ciclo(plano):
    """Problemas do ciclo 1: o que falta em cada trabalho e a conta do tempo."""
    equipe = plano["equipe"]
    if not (equipe["pessoas"] and equipe["horas_por_pessoa"] and equipe["fator"]):
        return ["FALTA: preencha a equipe: pessoas, horas_por_pessoa e fator"]
    ciclo = [t for t in plano["trabalhos"] if t["ciclo"] == 1]
    if not ciclo:
        return ["FALTA: nenhum trabalho está no ciclo 1"]
    dentro = {t["id"] for t in ciclo}
    problemas = []
    for t in ciclo:
        if not t["pronto"]:
            problemas.append(f"FALTA: {t['id']}: como saber que está pronto?")
        if t["responsavel"] not in equipe["pessoas"]:
            problemas.append(f"FALTA: {t['id']}: responsável que seja da equipe")
        if t["valor"] == "fora":
            problemas.append(f"CONFUSO: {t['id']} está fora e está no ciclo")
        for outro in t["depende"]:
            if outro not in dentro:
                problemas.append(f"PRESO: {t['id']} espera {outro}, que não está no ciclo")
    soma, cabe = sum(t["horas"] or 0 for t in ciclo), espaco(equipe)
    if soma > cabe:
        problemas.append(f"NÃO CABE: {soma} h estimadas, e o ciclo comporta {cabe:.1f} h")
    return problemas


def main(arquivo="plano.json"):
    """Mostra os problemas ou o resumo do ciclo."""
    plano = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    problemas = da_lista(plano["trabalhos"]) + do_ciclo(plano)
    if problemas:
        print("\n".join(problemas))
        sys.exit(f"{len(problemas)} para resolver")
    soma = sum(t["horas"] for t in plano["trabalhos"] if t["ciclo"] == 1)
    print(f"OK: ciclo 1 com {soma} h estimadas, e cabem {espaco(plano['equipe']):.1f} h")


if __name__ == "__main__":
    main(*sys.argv[1:2])
