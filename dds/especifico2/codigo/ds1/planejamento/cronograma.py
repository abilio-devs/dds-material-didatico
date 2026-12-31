"""Distribui os trabalhos em ciclos de uma semana e escreve o cronograma.md."""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

from confere_plano import da_lista, do_ciclo, espaco

PESO = {"essencial": 0, "importante": 1, "desejável": 2}


def segundas(calendario):
    """Gera a segunda-feira de cada semana com projeto."""
    dia = date.fromisoformat(calendario["inicio"])
    dia -= timedelta(days=dia.weekday())
    pular = {date.fromisoformat(d) for d in calendario["sem_projeto"]}
    while True:
        if not any(dia <= p < dia + timedelta(days=7) for p in pular):
            yield dia
        dia += timedelta(days=7)


def distribuir(trabalhos, cabe):
    """Respeita o ciclo 1 da equipe e enche os outros por valor, sem furar dependência.

    Devolve (ciclos, sobra). Na sobra ficam os que nunca podem começar.
    """
    ciclos = [[t for t in trabalhos if t["ciclo"] == 1]]
    feitos = {t["id"] for t in ciclos[0]}
    faltam = [t for t in trabalhos if t["valor"] != "fora" and t["id"] not in feitos]
    while faltam:
        ciclo, livre = [], cabe
        while True:
            podem = [t for t in faltam
                     if t["horas"] <= livre and set(t["depende"]) <= feitos]
            if not podem:
                break
            t = min(podem, key=lambda t: PESO[t["valor"]])
            ciclo.append(t)
            faltam.remove(t)
            feitos.add(t["id"])
            livre -= t["horas"]
        if not ciclo:
            break
        ciclos.append(ciclo)
    return ciclos, faltam


def main(arquivo="plano.json", destino="cronograma.md"):
    """Escreve a tabela dos ciclos e diz o que passa do prazo."""
    plano = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    if da_lista(plano["trabalhos"]) + do_ciclo(plano):
        sys.exit("Rode o confere_plano.py e resolva os problemas antes.")
    if not (plano["calendario"]["inicio"] and plano["calendario"]["prazo"]):
        sys.exit("Preencha o inicio e o prazo no calendario, como 2027-08-09.")
    prazo = date.fromisoformat(plano["calendario"]["prazo"])
    ciclos, sobra = distribuir(plano["trabalhos"], espaco(plano["equipe"]))
    linhas = ["# Cronograma", "", "| Ciclo | Semana de | Trabalhos | Horas |", "| --- | --- | --- | --- |"]
    atrasados = []
    for n, (dia, ciclo) in enumerate(zip(segundas(plano["calendario"]), ciclos), 1):
        nomes = "; ".join(f"{t['id']} {t['titulo']}" for t in ciclo)
        linhas.append(f"| {n} | {dia:%d/%m} | {nomes} | {sum(t['horas'] for t in ciclo)} |")
        if dia + timedelta(days=4) > prazo:
            atrasados += ciclo
    Path(destino).write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas[2:]))
    for t in atrasados:
        print(f"DEPOIS DO PRAZO: {t['id']} {t['titulo']} ({t['valor']})")
    for t in sobra:
        print(f"PRESO: {t['id']} {t['titulo']}: espera algo que nunca fica pronto, ou não cabe num ciclo")
    if not atrasados and not sobra:
        print(f"OK: tudo termina até {prazo:%d/%m}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
