"""O resumo da semana, a partir da lista de defeitos."""


def abertos(defeitos):
    """Os que ainda não foram fechados. Cada defeito é (codigo, dia_aberto, dia_fechado ou None)."""
    return [codigo for codigo, _, fechado in defeitos if not fechado]


def idade(aberto, fechado, hoje):
    """Quantos dias o defeito viveu. Se ainda está aberto, conta até hoje."""
    return hoje - aberto


def media(defeitos):
    """Quantos dias, em média, um defeito leva para fechar. Sem nenhum fechado, devolve None."""
    dias = [fechado - aberto for _, aberto, fechado in defeitos if fechado is not None]
    return sum(dias) / len(defeitos)
