"""A caderneta de quem cuida das trilhas. Anota sem sinal e manda quando ele volta. Três defeitos."""


def sincronizar(pendentes, enviar):
    """Manda cada anotação. Devolve as que ainda faltam mandar."""
    for anotacao in pendentes:
        try:
            enviar(anotacao)
        except ConnectionError:
            return []
    return []


def anotar(pendentes, texto, codigo):
    """Acrescenta uma anotação. O mesmo código não entra duas vezes."""
    pendentes.append({"codigo": codigo, "texto": texto})
    return pendentes
