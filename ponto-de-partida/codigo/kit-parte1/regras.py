"""As regras da triagem do help desk."""

PRAZOS = {"alta": 2, "média": 24, "baixa": 120}  # horas para resolver


def classificar(sala_inteira, impede):
    """Devolve "alta", "média" ou "baixa"."""
    if sala_inteira:
        return "alta"
    if impede:
        return "média"
    return "baixa"


def atrasado(prioridade, horas):
    """Devolve True se o chamado passou do prazo da sua prioridade."""
    return False  # Passo 6: troque esta linha pela regra certa
