"""Capítulo EL10: as decisões da Estação 1.0, as mesmas do estacao.ino."""

LIGA_EM = 28.0  # °C
DESLIGA_EM = 26.0  # °C
UMID_MAX = 70.0  # %


def decidir_ventilador(temp, ligado):
    """Devolve True se o ventilador deve ficar ligado.

    Histerese: liga a partir de LIGA_EM, desliga só a partir de DESLIGA_EM.
    Entre os dois, mantém o estado anterior (ligado).
    """
    if temp >= LIGA_EM:
        return True
    if temp <= DESLIGA_EM:
        return False
    return ligado


def decidir_alerta(temp, umid):
    """Devolve True se o LED de alerta deve acender."""
    return temp >= LIGA_EM or umid > UMID_MAX


if __name__ == "__main__":
    ligado = False
    for temp in [25.0, 27.0, 28.2, 27.0, 26.5, 26.0, 27.0]:
        ligado = decidir_ventilador(temp, ligado)
        print(f"{temp:.1f} °C -> ventilador {'LIGADO' if ligado else 'desligado'}")
