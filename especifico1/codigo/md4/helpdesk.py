"""Classes do help desk. Comece pelo Passo 2 do capítulo."""

PRAZOS = {"alta": 2, "média": 24, "baixa": 120}  # horas corridas, RN02
LIMITE_RESPOSTA = 72                             # horas, RN03 na versão 1.1
LIMITE_REABERTURA = 120                          # horas, RN04


class Tecnico:
    """Quem atende chamados."""

    def __init__(self, matricula, nome):
        self.matricula = matricula
        self.nome = nome
