"""O borboletário avisa a manutenção quando o ar seca. Tem 5 defeitos."""

SECO, UMIDO = 60, 70      # % de umidade
VELHA_S = 600


class Central:
    """postar(sala, texto) devolve o código da resposta, ou levanta OSError."""

    def __init__(self, postar):
        self.postar = postar
        self.vistas = set()
        self.em_alerta = set()
        self.espera = []

    def receber(self, leitura, agora):
        """leitura: aparelho, sala, partida, seq, umidade, qualidade e medido_em."""
        chave = leitura["seq"]
        if chave in self.vistas:
            return
        self.vistas.add(chave)
        if leitura["qualidade"] == "sem_medida":
            leitura["umidade"] = 0
        sala = leitura["sala"]
        if leitura["umidade"] < SECO:
            self.espera.append((leitura["aparelho"], f"umidade em {leitura['umidade']}%"))
        elif leitura["umidade"] >= UMIDO:
            self.em_alerta.discard(sala)
        self.entregar()

    def entregar(self):
        while self.espera:
            try:
                codigo = self.postar(*self.espera[0])
            except OSError:
                self.espera.clear()
                return
            if codigo >= 500:
                return
            self.espera.pop(0)
