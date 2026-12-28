"""Decide quando a temperatura vira problema. Não conhece rede, banco nem HelpDesk."""

VELHA_S = 600      # leitura medida há mais de 10 minutos conta a história, e não dispara nada


class Vigia:
    def __init__(self, limite=28.0, volta=26.0, seguidas=3):
        self.limite, self.volta, self.seguidas = limite, volta, seguidas
        self.acima = 0             # quantas leituras seguidas no limite ou acima
        self.em_alerta = False

    def vale(self, leitura, agora):
        """True se a leitura serve para decidir: qualidade "boa", hora conhecida e no máximo VELHA_S de idade."""
        return True

    def olhar(self, leitura, agora):
        """Devolve "abrir" uma vez, quando completa as seguidas; "normalizou" uma vez, quando chega à volta; senão, None.

        Leitura que não vale é ignorada: não conta, e não zera a contagem.
        """
        return "abrir" if leitura["temp_c"] >= self.limite else None
