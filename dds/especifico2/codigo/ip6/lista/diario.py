"""O diário da virada: o que foi combinado e o que aconteceu. Os horários vêm em minutos.

plano = {"A": 5, "B": 10}                 quanto cada etapa deveria levar
real  = {"A": (0, 5), "B": (5, 25)}       quando cada uma começou e acabou
"""


def atrasos(plano, real):
    """{etapa: minutos a mais}, só das que passaram do combinado."""
    achados = {}
    for etapa, combinado in plano.items():
        if etapa in real:
            comeco, fim = real[etapa]
            a_mais = (fim - comeco) - combinado
            if a_mais >= 0:
                achados[etapa] = a_mais
    return achados


def esquecidas(plano, real):
    """As etapas do plano que ninguém anotou."""
    return [etapa for etapa in plano if etapa in real]


def sem_sistema(real, fechou, abriu):
    """Quantos minutos as pessoas ficaram sem sistema: do fim da etapa que fechou ao fim da que abriu."""
    return real[abriu][1] - real[fechou][0]


def maior_atraso(plano, real):
    """A etapa que mais atrasou, ou None."""
    achados = atrasos(plano, real)
    return max(achados) if achados else None
