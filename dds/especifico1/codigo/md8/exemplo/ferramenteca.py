"""Classes da ferramenteca do bairro."""

PRAZO = 7        # dias, RN02
SUSPENSAO = 30   # dias, RN03


class Emprestimo:
    """Uma ferramenta com um morador. Os dias são números inteiros."""

    def __init__(self, morador, ferramenta, dia):
        self.morador = morador
        self.ferramenta = ferramenta
        self.dia = dia
        self.devolvido_em = None

    def devolver(self, dia):
        """RF02: registra o dia da devolução."""
        self.devolvido_em = dia

    def atrasado(self, dia):
        """RN02: True depois do prazo."""
        return dia - self.dia > PRAZO


class Ferramenteca:
    """Guarda os empréstimos."""

    def __init__(self):
        self.emprestimos = []

    def emprestar(self, morador, ferramenta, dia):
        """RF01: cria o empréstimo."""
        novo = Emprestimo(morador, ferramenta, dia)
        self.emprestimos.append(novo)
        return novo
