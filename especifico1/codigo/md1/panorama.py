"""Mostra o que os chamados de março contam, antes de qualquer entrevista."""
import csv
from datetime import datetime

FORMATO = "%Y-%m-%d %H:%M"


def carregar(caminho="chamados_marco.csv"):
    """Lê o CSV e devolve a lista de chamados, um dicionário para cada linha."""
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def horas_ate_fechar(chamado):
    """Devolve quantas horas o chamado ficou aberto, ou None se não há fechamento."""
    if chamado["fechado_em"] == "":
        return None
    abertura = datetime.strptime(chamado["aberto_em"], FORMATO)
    fechamento = datetime.strptime(chamado["fechado_em"], FORMATO)
    return (fechamento - abertura).total_seconds() / 3600


def situacao(chamado):
    """Devolve "no prazo", "atrasado" ou "sem fechamento"."""
    horas = horas_ate_fechar(chamado)
    if horas is None:
        return "sem fechamento"
    if horas <= int(chamado["prazo"]):
        return "no prazo"
    return "atrasado"


def contar_por(chamados, campo):
    """Conta as três situações para cada valor do campo escolhido."""
    contagem = {}
    for chamado in chamados:
        grupo = contagem.setdefault(
            chamado[campo], {"no prazo": 0, "atrasado": 0, "sem fechamento": 0})
        grupo[situacao(chamado)] += 1
    return contagem


def mostrar(contagem, titulo):
    """Mostra a contagem como tabela."""
    print(f"{titulo:<12}{'total':>7}{'no prazo':>10}{'atrasado':>10}{'sem fech.':>11}")
    for valor, grupo in sorted(contagem.items()):
        print(f"{valor:<12}{sum(grupo.values()):>7}{grupo['no prazo']:>10}"
              f"{grupo['atrasado']:>10}{grupo['sem fechamento']:>11}")


if __name__ == "__main__":
    chamados = carregar()
    reabertos = [c for c in chamados if c["reaberto"] == "sim"]
    print(f"{len(chamados)} chamados, {len(reabertos)} reabertos\n")
    mostrar(contar_por(chamados, "canal"), "canal")
    print()
    mostrar(contar_por(chamados, "prioridade"), "prioridade")
