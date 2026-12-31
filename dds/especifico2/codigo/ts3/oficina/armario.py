"""Simulador do armário de encomendas. Uso: python armario.py"""


class Porta:
    """Uma porta do armário."""

    def __init__(self):
        self.situacao, self.codigo, self.horas, self.erros, self.idoso = "LIVRE", "", 0, 0, False

    def guardar(self, apartamento, codigo, idoso="n"):
        if self.situacao != "LIVRE":
            return f"recusado: a porta está {self.situacao}"
        if not 101 <= int(apartamento) < 804:
            return "recusado: apartamento de 101 a 804"
        if len(codigo) != 4:
            return "recusado: o código tem 4 algarismos"
        self.situacao, self.codigo, self.horas, self.erros, self.idoso = "OCUPADA", codigo, 0, 0, idoso == "s"
        return "guardado"

    def abrir(self, codigo):
        if self.situacao == "LIVRE":
            return f"recusado: a porta está {self.situacao}"
        if codigo != self.codigo:
            self.erros += 1
            if self.erros >= 3:
                self.situacao = "BLOQUEADA"
                return "código errado: porta bloqueada"
            return f"código errado: {self.erros} de 3"
        taxa = 5 if self.horas >= 48 and not self.idoso else 0
        self.situacao = "LIVRE"
        return f"aberta: taxa de R$ {taxa}"

    def desbloquear(self):
        if self.situacao != "BLOQUEADA":
            return f"recusado: a porta está {self.situacao}"
        self.situacao = "OCUPADA"
        return "desbloqueada"

    def esperar(self, horas):
        self.horas += int(horas)
        return f"passaram {self.horas} horas desde que guardou"


AJUDA = """guardar APARTAMENTO CODIGO [s, se a pessoa tem mais de 60]
abrir CODIGO
desbloquear
esperar HORAS
zerar
sair"""


def main():
    porta = Porta()
    print(AJUDA)
    while True:
        partes = input(f"[{porta.situacao}] > ").split()
        if not partes:
            continue
        comando, dados = partes[0], partes[1:]
        if comando == "sair":
            return
        if comando == "zerar":
            porta = Porta()
        elif comando in ("guardar", "abrir", "desbloquear", "esperar"):
            try:
                print(getattr(porta, comando)(*dados))
            except (TypeError, ValueError):
                print("não entendi: confira os dados\n" + AJUDA)
        else:
            print(AJUDA)


if __name__ == "__main__":
    main()
