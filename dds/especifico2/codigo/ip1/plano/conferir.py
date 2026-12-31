"""Procura buracos no plano de implantação. Uso: python conferir.py [plano.json]"""
import json
import sys

from calendario import dias_de_trabalho
from cronograma import comecos, total

METODOS = ("direta", "paralela", "piloto", "por etapas")


def vazio(texto):
    return not str(texto or "").strip()


def buracos(plano):
    """Uma frase para cada pergunta que o plano ainda não responde."""
    achados = []
    if plano["metodo"]["nome"] not in METODOS:
        achados.append("metodo: escolha um de " + ", ".join(METODOS))
    if vazio(plano["metodo"]["porque"]):
        achados.append("metodo: falta o porquê")
    for item in plano["infraestrutura"]:
        for campo, pergunta in (("onde", "onde"), ("quem_cuida", "quem cuida")):
            if vazio(item[campo]):
                achados.append(f"infraestrutura: {item['precisa']}: {pergunta}?")
    tarefas = plano["tarefas"]
    ids = {t["id"] for t in tarefas}
    for t in tarefas:
        if vazio(t["dono"]):
            achados.append(f"{t['id']}: ninguém é dono de “{t['nome']}”")
        achados += [f"{t['id']}: espera {outra}, que não existe" for outra in t["depois_de"] if outra not in ids]
    if all(outra in ids for t in tarefas for outra in t["depois_de"]):
        try:
            comecos(tarefas)
        except ValueError as erro:
            achados.append(f"tarefas: {erro}")
        else:
            fim = dias_de_trabalho(plano["inicio"], total(tarefas), plano["sem_aula"])[-1]
            if fim.isoformat() > plano["prazo"]:
                achados.append(f"prazo: o plano acaba em {fim:%d/%m}, depois do combinado")
    treinados = {t["quem"] for t in plano["treinamento"] if not vazio(t.get("como"))}
    achados += [f"treinamento: e {quem.lower()}?" for quem in plano["quem_usa"] if quem not in treinados]
    volta = plano["volta"]
    if not any(letra.isdigit() for letra in volta["gatilho"]):
        achados.append("volta: o gatilho precisa de um número")
    achados += [f"volta: falta dizer {campo.replace('_', ' ')}" for campo in ("quem_decide", "como") if vazio(volta[campo])]
    return achados


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "plano.json"
    with open(arquivo, encoding="utf-8") as f:
        achados = buracos(json.load(f))
    print("\n".join("BURACO  " + frase for frase in achados) or "OK: o plano responde a tudo o que sei perguntar")
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
