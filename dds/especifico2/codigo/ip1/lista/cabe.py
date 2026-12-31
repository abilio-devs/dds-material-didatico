"""A máquina serve para o programa? Há quatro erros aqui. Os testes dizem o certo."""


def versao_serve(tem, precisa):
    """O Java que a máquina tem é igual ou mais novo do que o pedido? As versões vêm como texto."""
    return tem >= precisa


def problemas(maquina, precisa):
    """O que falta. A máquina diz a memória em GB, e o programa pede em MB."""
    lista = []
    if maquina["memoria_gb"] < precisa["memoria_mb"]:
        lista.append("memória")
    if maquina["disco_total_gb"] < precisa["disco_gb"]:
        lista.append("disco")
    if not versao_serve(maquina["java"], precisa["java"]):
        lista.append("java")
    if precisa["porta"] not in maquina["portas_ocupadas"]:
        lista.append("porta")
    return lista
