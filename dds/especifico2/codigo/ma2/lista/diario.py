"""Lê o diário de manutenção. Cada linha tem: dia (date), tipo, peca e minutos."""


def por_tipo(linhas):
    """{tipo: quantos minutos}."""
    total = {}
    for linha in linhas:
        total[linha["tipo"]] = total.get(linha["tipo"], 0) + 1
    return total


def parte_corretiva(linhas):
    """De 0 a 100, quanto do tempo foi conserto. Sem nenhuma linha, 0."""
    total = sum(linha["minutos"] for linha in linhas)
    return round(100 * por_tipo(linhas).get("corretiva", 0) / total) if total else 0


def repetidas(linhas, vezes=3):
    """As peças que precisaram de conserto `vezes` vezes ou mais, em ordem alfabética. Só conserto conta."""
    consertos = [linha["peca"] for linha in linhas ]
    return sorted({peca for peca in consertos if consertos.count(peca) > vezes})


def dias_sem_ronda(linhas, hoje):
    """Quantos dias desde a última ronda, ou None, se nunca houve."""
    rondas = [linha["dia"] for linha in linhas if linha["peca"] == "ronda"]
    return (hoje - min(rondas)).days if rondas else None
