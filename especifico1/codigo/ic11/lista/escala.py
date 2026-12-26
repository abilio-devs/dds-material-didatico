"""Exercício 16: o guarda-vidas do plantão. A quem o alerta vai?"""


def de_plantao(hora, escala):
    """escala: [(nome, começo, fim)], em horas de 0 a 24. O fim não entra. Um turno pode virar a noite: (22, 6).

    Devolve o nome, ou None se ninguém cobre essa hora.
    """
    return escala[0][0]
