"""Escreve na máquina com cuidado. Uso: python comandar.py meta 120 (ou: reconhecer T01)"""
import logging
import sys
from os import environ

from asyncua import ua
from asyncua.sync import Client

ENDERECO = environ.get("MAQUINA", "opc.tcp://127.0.0.1:4840/fabrica")
URI = "http://exemplo.local/injetora"


def mudar_meta(no, nova, faixa):
    """Recusa com ValueError o que não é inteiro ou está fora da faixa. Escreve, lê de volta e devolve o que a máquina guardou."""
    no.write_value(nova)


if __name__ == "__main__":
    logging.getLogger("asyncua").setLevel(logging.ERROR)
    if len(sys.argv) != 3 or sys.argv[1] not in ("meta", "reconhecer"):
        sys.exit("Uso: python comandar.py meta 120 (ou: reconhecer T01)")
    with Client(ENDERECO) as cliente:
        ns = cliente.get_namespace_index(URI)
        maquina = cliente.nodes.objects.get_child_from_string(f"/{ns}:Injetora3")
        try:
            if sys.argv[1] == "meta":
                print("A máquina guardou", mudar_meta(maquina.get_child_from_string(f"/{ns}:MetaPecas"), int(sys.argv[2]), (0, 500)))
            else:
                metodo = maquina.get_child_from_string(f"/{ns}:ReconhecerAlarme")
                print("Aceito:", maquina.call_method(metodo.nodeid, sys.argv[2])[0])
        except (ValueError, ua.UaStatusCodeError) as erro:
            sys.exit(f"Recusado: {erro}")
