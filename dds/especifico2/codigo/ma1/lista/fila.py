"""A fila da central. Cada chamado tem: numero, prioridade, vence (minutos), situacao e nivel."""

ORDEM = {"alta": 0, "média": 1, "baixa": 2}
PARADOS = ("resolvido", "fechado")


def abertos(chamados):
    """Os que ainda dão trabalho."""
    return [c for c in chamados if c["situacao"] != "fechado"]


def proximo(chamados):
    """O número do próximo: maior prioridade e, no empate, o que vence antes. Quem aguarda a pessoa não conta. Sem nenhum, None."""
    fila = sorted([c for c in abertos(chamados) if c["situacao"] != "aguardando"],
                  key=lambda c: (c["prioridade"], c["vence"]))
    return fila[0]["numero"] if fila else None


def estourados(chamados, agora):
    """Os números que passaram do prazo. Quem espera resposta da pessoa fica com o relógio parado."""
    return [c["numero"] for c in abertos(chamados) if c["vence"] > agora and c["situacao"] != "aguardando"]


def por_nivel(chamados):
    """{nível: quantos abertos}."""
    contagem = {}
    for chamado in abertos(chamados):
        contagem[chamado["nivel"]] = contagem.get(chamado["nivel"], 1)
    return contagem
