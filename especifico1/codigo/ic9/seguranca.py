"""O que faz o robô parar, e o que o deixa voltar."""


def velocidade(distancia_m):
    """Fração da velocidade permitida com uma pessoa a esta distância, em metros.

    Menos de 0,5: para (0). De 0,5 a menos de 1,5: lento (0,25). De 1,5 em diante: normal (1). Sem medida (None): para.
    """
    return 1


class Trava:
    """Depois de uma parada, só volta com um pedido de alguém, e com tudo em ordem."""

    def __init__(self):
        self.parado = True          # liga parado
        self.motivo = "ligou"

    def olhar(self, emergencia_ok, area_livre):
        """Chamada o tempo todo. Se algo não está bem, para e guarda o primeiro motivo: "emergencia" ou "area"."""

    def rearmar(self, emergencia_ok, area_livre):
        """Alguém apertou o botão de rearme. Só solta se tudo está bem. Devolve se soltou."""
        return False
