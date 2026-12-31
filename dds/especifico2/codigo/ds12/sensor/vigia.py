"""Decide quando o calor vira aviso. É o vigia do IC11, mais curto. Pronto."""


class Vigia:
    """Três medidas seguidas no limite ou acima: avisa uma vez. Só volta a avisar depois de esfriar até a volta."""

    def __init__(self, limite=28.0, volta=26.0, seguidas=3):
        self.limite, self.volta, self.seguidas = limite, volta, seguidas
        self.acima = 0
        self.em_alerta = False

    def olhar(self, valor):
        """Devolve True quando é hora de avisar."""
        if valor <= self.volta:
            self.em_alerta = False
        self.acima = self.acima + 1 if valor >= self.limite else 0
        if self.acima >= self.seguidas and not self.em_alerta:
            self.em_alerta = True
            return True
        return False
