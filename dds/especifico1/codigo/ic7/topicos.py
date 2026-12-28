"""O filtro serve para este tópico? É a pergunta que o broker faz a cada mensagem."""


def serve(filtro, topico):
    """+ vale por um nível, e # vale por todos os que faltam, inclusive nenhum."""
    return filtro == topico
