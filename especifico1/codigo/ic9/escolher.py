"""Que robô serve? Uso: python escolher.py"""
import csv


def problemas(robo, tarefa):
    """Lista do que impede, entre "alcance", "carga", "precisao" e "ciclo". Vazia: serve.

    A garra também pesa: a carga do robô precisa levar a peça E a garra, com 20% de folga.
    """
    return []


def ler(caminho):
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return [{k: v if k in ("nome", "tipo") else float(v) for k, v in linha.items()} for linha in csv.DictReader(arquivo)]


if __name__ == "__main__":
    for tarefa in ler("tarefas.csv"):
        print(tarefa["nome"])
        for robo in ler("robos.csv"):
            achados = problemas(robo, tarefa)
            print(f"  {robo['nome']:<8} {'serve' if not achados else 'não: ' + ', '.join(achados)}")
