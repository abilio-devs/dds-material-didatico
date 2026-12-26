"""Um broker de papel: cabe na cabeça e mostra o que o de verdade faz."""
from topicos import serve


class Correio:
    def __init__(self):
        self.assinaturas = []     # pares (nome, filtro)
        self.guardadas = {}       # tópico: último texto guardado
        self.testamentos = {}     # nome: (tópico, texto, guardar)
        self.caixas = {}          # nome: o que cada um recebeu

    def conectar(self, nome, testamento=None):
        """Pronto. O testamento fica com o broker enquanto a pessoa está ligada."""
        self.caixas.setdefault(nome, [])
        self.testamentos[nome] = testamento

    def assinar(self, nome, filtro):
        """Anota o interesse e entrega, na hora, as guardadas que servem."""
        self.assinaturas.append((nome, filtro))

    def publicar(self, topico, texto, guardar=False):
        """Entrega a quem assinou. Com guardar, fica a última; guardar texto vazio apaga."""

    def sair(self, nome):
        """Pronto. Despediu-se: ninguém lê o testamento."""
        self.testamentos.pop(nome, None)
        self.assinaturas = [par for par in self.assinaturas if par[0] != nome]

    def cair(self, nome):
        """Pronto. Sumiu sem se despedir: o broker publica o testamento."""
        testamento = self.testamentos.get(nome)
        self.sair(nome)
        if testamento:
            self.publicar(*testamento)
