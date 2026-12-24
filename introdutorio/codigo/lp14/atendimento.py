"""Atendimento dos chamados: fila (ordem de chegada) e pilha (desfazer)."""


def atender(fila, historico):
    """Tira o primeiro chamado da fila e guarda no histórico.

    fila: deque com os chamados, na ordem de chegada (FIFO).
    historico: lista usada como pilha (LIFO) dos chamados atendidos.
    Devolve o chamado atendido, ou None se a fila estiver vazia.
    """
    if len(fila) == 0:
        return None
    chamado = fila.popleft()
    historico.append(chamado)
    return chamado


def desfazer(fila, historico):
    """Devolve o último chamado atendido para o começo da fila.

    Devolve o chamado que voltou, ou None se não há nada para desfazer.
    """
    if len(historico) == 0:
        return None
    chamado = historico.pop()
    fila.appendleft(chamado)
    return chamado
