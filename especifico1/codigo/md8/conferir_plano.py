"""Põe as tarefas do plano em ordem e aponta o que impede de começar."""
import json
import sys
from pathlib import Path

PESO = {"essencial": 0, "importante": 1, "desejável": 2}


def ordenar(tarefas):
    """Devolve (ordem, presas). Presa é a tarefa que nunca pode começar."""
    prontas, ordem, faltam = set(), [], list(tarefas)
    while True:
        livres = [t for t in faltam if set(t["depende"]) <= prontas]
        if not livres:
            return ordem, faltam
        proxima = min(livres, key=lambda t: PESO[t["prioridade"]])
        ordem.append(proxima)
        prontas.add(proxima["id"])
        faltam.remove(proxima)


def avisos(tarefas, requisitos):
    """O que falta no plano: pronto vazio, essencial esquecido e tarefa grande demais."""
    cobertos = {codigo for t in tarefas for codigo in t["requisitos"]}
    lista = [f"FALTA: {r['id']} é essencial e não está em nenhuma tarefa" for r in requisitos
             if r["prioridade"] == "essencial" and r["id"] not in cobertos]
    for t in tarefas:
        if not t["pronto"]:
            lista.append(f"FALTA: {t['id']}: como saber que está pronta?")
        if t["aulas"] > 6:
            lista.append(f"DIVIDA: {t['id']}: {t['aulas']} aulas numa tarefa só")
    return lista


def main(plano="plano.json", requisitos="../md2/requisitos.json"):
    """Mostra a ordem, com a soma das aulas, e os avisos."""
    tarefas, lista = (json.loads(Path(a).read_text(encoding="utf-8"))
                      for a in (plano, requisitos))
    ordem, presas = ordenar(tarefas)
    total = 0
    for n, t in enumerate(ordem, 1):
        total += t["aulas"]
        print(f"{n:>2}. {t['id']} {t['nome']} ({t['prioridade']}, {t['aulas']} aulas, soma {total})")
    if presas:
        print("PRESAS, uma espera a outra:", ", ".join(t["id"] for t in presas))
    print("\n".join(avisos(tarefas, lista)) or "OK: o plano pode começar")


if __name__ == "__main__":
    main(*sys.argv[1:3])
