"""Busca e ordenação de chamados."""


def buscar_por_numero(fila, numero):
    """Devolve o chamado com esse número, ou None se não existir.

    Busca sequencial: olha um chamado de cada vez, do começo ao fim.
    """
    for chamado in fila:
        if chamado["numero"] == numero:
            return chamado
    return None


def buscar_por_sala(fila, sala):
    """Devolve a lista de chamados de uma sala (pode ser vazia)."""
    encontrados = []
    for chamado in fila:
        if chamado["sala"] == sala:
            encontrados.append(chamado)
    return encontrados


def busca_binaria(numeros, alvo):
    """Devolve a posição do alvo numa lista JÁ ORDENADA, ou -1.

    A cada passo, olha o meio e descarta a metade onde o alvo não pode estar.
    """
    inicio = 0
    fim = len(numeros) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if numeros[meio] == alvo:
            return meio
        if numeros[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1


def ordenar_por_prazo(fila):
    """Devolve uma lista NOVA, com os chamados do menor para o maior prazo.

    Usa o método da bolha (bubble sort). A fila original não muda.
    """
    copia = fila.copy()
    n = len(copia)
    for passada in range(n - 1):
        for i in range(n - 1 - passada):
            if copia[i]["prazo"] > copia[i + 1]["prazo"]:
                copia[i], copia[i + 1] = copia[i + 1], copia[i]
    return copia
