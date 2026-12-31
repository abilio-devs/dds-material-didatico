"""Do que depende o quê, e quando acaba. Uso: python cronograma.py [plano.json]"""
import json
import sys

from calendario import dias_de_trabalho


def comecos(tarefas):
    """Em que dia cada tarefa pode começar. O primeiro dia é o 0.

    Uma tarefa começa quando a ÚLTIMA das que ela espera termina.
    Se elas se esperam em círculo, levanta ValueError.
    """
    raise NotImplementedError("escreva no Passo 7")


def total(tarefas):
    """Quantos dias de trabalho o plano inteiro leva."""
    inicio = comecos(tarefas)
    return max(inicio[t["id"]] + t["dias"] for t in tarefas)


def folgas(tarefas):
    """Quantos dias cada tarefa pode atrasar sem empurrar o fim do plano."""
    raise NotImplementedError("escreva no Passo 7")


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "plano.json"
    with open(arquivo, encoding="utf-8") as f:
        plano = json.load(f)
    tarefas = plano["tarefas"]
    inicio, folga, fim = comecos(tarefas), folgas(tarefas), total(tarefas)
    dias = dias_de_trabalho(plano["inicio"], fim, plano["sem_aula"])
    for t in sorted(tarefas, key=lambda t: (inicio[t["id"]], t["id"])):
        i = inicio[t["id"]]
        barra = "." * i + "#" * t["dias"] + "." * (fim - i - t["dias"])
        aviso = "sem folga" if folga[t["id"]] == 0 else f"folga de {folga[t['id']]}"
        de, ate = dias[i], dias[i + t["dias"] - 1]
        print(f"{t['id']}  {barra}  {de:%d/%m} a {ate:%d/%m}  {aviso:<11}  {t['nome']}")
    print(f"\n{fim} dias de trabalho, de {dias[0]:%d/%m} a {dias[-1]:%d/%m}: "
          f"{(dias[-1] - dias[0]).days + 1} dias no calendário")


if __name__ == "__main__":
    main()
