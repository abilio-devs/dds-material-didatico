"""Quanto tempo leva? Três palpites para cada trabalho."""


def prever(melhor, provavel, pior):
    """A média que dá peso 4 ao palpite mais provável."""
    if melhor > pior:
        raise ValueError("a ordem é melhor, provável, pior")
    return melhor + 4 * provavel + pior / 6


def total(trabalhos):
    """A soma das previsões de vários trabalhos."""
    return sum(prever(*trabalho) for trabalho in trabalhos)


def dias(minutos, por_dia):
    """Quantos dias são precisos. Dia começado conta inteiro."""
    return int(minutos // por_dia)
