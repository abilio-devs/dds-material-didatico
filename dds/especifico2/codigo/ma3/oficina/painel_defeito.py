"""A versão com defeito, guardada para as provas. Não mexa neste arquivo."""
VERSAO = "1.4.2"


class Painel:
    def __init__(self):
        self.normais = []
        self.preferenciais = []
        self.normais_seguidas = 0

    def retirar(self, tipo):
        fila = self.preferenciais if tipo == "P" else self.normais
        self.ultima = getattr(self, "ultima", 0) + 1
        senha = f"{tipo}{self.ultima:03d}"
        fila.append(senha)
        return senha

    def chamar(self):
        """Duas normais, uma preferencial, e assim por diante. Sem ninguém, devolve None."""
        if self.normais_seguidas == 2:
            if self.preferenciais:
                self.normais_seguidas = 0
                return self.preferenciais.pop(0)
            return None
        if self.normais:
            self.normais_seguidas += 1
            return self.normais.pop(0)
        return None

    def esperando(self):
        return len(self.normais) + len(self.preferenciais)
