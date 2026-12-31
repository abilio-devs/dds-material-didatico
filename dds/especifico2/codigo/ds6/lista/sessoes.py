"""As sessões de um cinema. Funciona numa demonstração. Tem três defeitos."""

DURACAO = 30 * 60  # segundos parado até a sessão acabar


class Sessoes:
    def __init__(self):
        self.abertas = {}
        self.proxima = 1

    def entrar(self, usuario, agora):
        """Abre uma sessão e devolve o código que vai para o cookie."""
        codigo = str(self.proxima)
        self.proxima += 1
        self.abertas[codigo] = (usuario, agora)
        return codigo

    def quem(self, codigo, agora):
        """Devolve o usuário da sessão, ou None. Cada uso renova o prazo."""
        if codigo not in self.abertas:
            return None
        usuario, _ = self.abertas[codigo]
        self.abertas[codigo] = (usuario, agora)
        return usuario

    def sair(self, codigo):
        """Encerra a sessão."""
        return "Até logo!"
