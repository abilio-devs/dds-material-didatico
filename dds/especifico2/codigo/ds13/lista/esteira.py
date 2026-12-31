"""Uma esteira de brinquedo: roda os passos em ordem e, no fim, publica. Tem 3 defeitos, um por commit."""


def rodar(passos, publicar, ramo):
    """passos é uma lista de (nome, função). Cada função devolve True se deu certo, ou lança um erro.

    Para no primeiro que falhar. Só publica se TODOS passaram e se o ramo é a main. Devolve o relatório.
    """
    relatorio = []
    for nome, passo in passos:
        try:
            certo = passo()
        except Exception:
            certo = None
        relatorio.append(f"{nome}: {'falhou' if certo is False else 'ok'}")
    publicar()
    relatorio.append("publicado")
    return relatorio
