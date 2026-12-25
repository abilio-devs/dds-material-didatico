"""Classes da excursão da associação."""

VAGAS = 44            # RN01
DIAS_DEVOLUCAO = 10   # RN02


class Inscricao:
    """Uma pessoa numa viagem."""

    def __init__(self, codigo, menor):
        self.codigo = codigo
        self.menor = menor
        self.autorizada = False

    def pode_embarcar(self):
        """RN03: menor só com autorização."""
        return self.autorizada or not self.menor


class Viagem:
    """Guarda os inscritos e a fila. Os dias são números inteiros."""

    def __init__(self, dia):
        self.dia = dia
        self.inscritos = []
        self.fila = []

    def inscrever(self, inscricao):
        """RF01: devolve onde a pessoa ficou."""
        lista = self.inscritos if len(self.inscritos) < VAGAS else self.fila
        lista.append(inscricao)
        return "inscrita" if lista is self.inscritos else "na fila"

    def desistir(self, inscricao, dia):
        """RF02: tira da viagem e devolve True se há dinheiro a receber."""
        self.inscritos.remove(inscricao)
        return self.dia - dia >= DIAS_DEVOLUCAO

    def sem_autorizacao(self):
        """RF03: quem ainda não pode embarcar."""
        return [i for i in self.inscritos if not i.pode_embarcar()]
