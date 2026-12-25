"""A fila do help desk: uma lista em que cada chamado é um dicionário."""

CHAMADOS = [
    {"sala": "Lab 2", "problema": "Sem internet", "horas": 1, "fechado": False},
    {"sala": "204", "problema": "Mouse falhando", "horas": 130, "fechado": True},
    {"sala": "Lab 2", "problema": "Computador 5 trava", "horas": 26, "fechado": False},
    {"sala": "Biblioteca", "problema": "Impressora sem papel", "horas": 5, "fechado": False},
]


def contar_por_sala(chamados):
    """Devolve um dicionário com o número de chamados de cada sala."""
    contagem = {}
    for chamado in chamados:
        sala = chamado["sala"]
        contagem[sala] = contagem.get(sala, 0) + 1
    return contagem


def merece_visita(chamado):
    """Devolve True se o chamado está aberto e já passou de 24 horas."""
    return not chamado["fechado"] and chamado["horas"] > 24


def mais_antigo(chamados):
    """Devolve o chamado aberto há mais horas, ou None se todos estão fechados."""
    return None  # Passo 4: escreva o laço que procura


if __name__ == "__main__":
    print(contar_por_sala(CHAMADOS))
    for chamado in CHAMADOS:
        if merece_visita(chamado):
            print("visitar:", chamado["sala"], "-", chamado["problema"])
