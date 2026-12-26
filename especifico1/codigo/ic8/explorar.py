"""Pergunta à máquina o que ela tem. Uso: python explorar.py"""
import logging
from os import environ

from asyncua import ua
from asyncua.sync import Client

ENDERECO = environ.get("MAQUINA", "opc.tcp://127.0.0.1:4840/fabrica")


def enxugar(valor):
    """Deixa curtos os três tipos compridos: unidade, faixa e argumentos. Pronta."""
    if isinstance(valor, ua.EUInformation):
        return valor.DisplayName.Text
    if isinstance(valor, ua.Range):
        return f"de {valor.Low:g} a {valor.High:g}"
    if isinstance(valor, list):
        return ", ".join(argumento.Name for argumento in valor)
    return valor


def descrever(no):
    """Uma linha sobre o nó. Pronta."""
    nome, classe = no.read_browse_name(), no.read_node_class()
    linha = f"{nome.NamespaceIndex}:{nome.Name}"
    if classe == ua.NodeClass.Method:
        return linha + "  (dá para chamar)"
    if classe == ua.NodeClass.Variable:
        valor = no.read_data_value(raise_on_bad_status=False)
        linha += f" = {enxugar(valor.Value.Value)}  [{valor.StatusCode.name}]"
        if ua.AccessLevel.CurrentWrite in no.get_user_access_level():
            linha += "  (dá para escrever)"
    return linha


def percorrer(no, nivel=0):
    """Devolve as linhas do nó e de tudo o que está dentro dele, com dois espaços por nível."""
    return [descrever(no)]


if __name__ == "__main__":
    logging.getLogger("asyncua").setLevel(logging.ERROR)
    with Client(ENDERECO) as cliente:
        for no in cliente.nodes.objects.get_children():
            if no.nodeid.NamespaceIndex > 0:      # o 0 é do próprio padrão
                print("\n".join(percorrer(no)))
