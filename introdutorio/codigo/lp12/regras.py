"""Regras de triagem do help desk: prioridade e prazo dos chamados."""

PRAZOS = {"alta": 2, "média": 24, "baixa": 120}


def classificar(sala_inteira, impede_trabalho):
    """Devolve a prioridade do chamado: "alta", "média" ou "baixa".

    sala_inteira: True se o problema afeta a sala inteira.
    impede_trabalho: True se impede alguém de trabalhar.
    """
    if sala_inteira:
        return "alta"
    if impede_trabalho:
        return "média"
    return "baixa"


def calcular_prazo(prioridade):
    """Devolve o prazo de atendimento, em horas, para a prioridade."""
    return PRAZOS[prioridade]


def prioridade_valida(texto):
    """Devolve True se o texto é uma prioridade conhecida."""
    return texto in PRAZOS


def proximo_numero(fila):
    """Devolve o número do próximo chamado: o maior da fila mais 1."""
    maior = 0
    for chamado in fila:
        if chamado["numero"] > maior:
            maior = chamado["numero"]
    return maior + 1
