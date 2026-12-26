"""Exercício 6: o quebra-gelo sem sinal guarda as mensagens para mandar depois."""


class Fila:
    """Guarda até `limite` mensagens. Cheia, joga fora a mais velha e conta em `perdidas`."""

    def __init__(self, limite):
        self.limite = limite
        self.itens = []
        self.perdidas = 0

    def guardar(self, mensagem):
        self.itens.append(mensagem)

    def esvaziar(self, enviar):
        """Manda da mais velha para a mais nova. Se enviar() devolver False, para e fica com o resto."""
