"""Exercício 15 da Lista do BD10: complete as três funções e rode  pytest lista

Cada função recebe a COLEÇÃO (o banco.chamados do pymongo) e usa find, aggregate
ou update_one, como no mongosh. O teste usa o mongomock: um MongoDB de mentira, na
memória, com os 80 chamados do livro. Não precisa de internet nem de Atlas.
"""

PRAZOS = {"alta": 2, "média": 24, "baixa": 120}


def fila(colecao):
    """Números dos chamados que não fecharam, do mais urgente para o menos urgente.

    Urgência = o prazo da prioridade (PRAZOS); no empate, quem abriu primeiro.
    Dica: busque com find (só os campos que precisa) e ordene com sorted e key, como no LP12.
    """
    raise NotImplementedError


def contar_por_status(colecao):
    """Dicionário {status: quantos}, com um aggregate e um $group."""
    raise NotImplementedError


def registrar_andamento(colecao, numero, texto, agora):
    """Põe um andamento {sequencia, data_hora, texto} no fim da lista e devolve a sequência.

    A sequência é o tamanho da lista + 1. Chamado "aberto" passa para "em atendimento"
    (a regra do Lista 12 do BD9, agora no Python). Chamado que não existe: ValueError.
    Texto vazio (ou só espaços): ValueError. O texto é gravado sem os espaços das pontas.
    """
    raise NotImplementedError
