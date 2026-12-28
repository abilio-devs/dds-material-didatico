"""Regras de negócio novas do help desk, escritas como funções."""

LIMITE_REABERTURA = 120  # horas: 5 dias corridos, decisão da coordenação


def pode_reabrir(horas_desde_o_fechamento):
    """RN04: devolve True se o chamado fechado ainda pode ser reaberto."""
    return horas_desde_o_fechamento <= LIMITE_REABERTURA
