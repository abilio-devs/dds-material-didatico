"""Leva a medida da máquina para o MQTT do IC7. Uso: python ponte.py (com a injetora e o broker ligados)"""
import json
import logging
import sys
import unicodedata
from os import environ

from asyncua.sync import Client

from conexao import BROKER, EQUIPE, PORTA, novo_cliente

ENDERECO = environ.get("MAQUINA", "opc.tcp://127.0.0.1:4840/fabrica")
URI = "http://exemplo.local/injetora"


def sem_acento(texto):
    """Minúsculas, sem acento nem espaço. Pronta."""
    separado = unicodedata.normalize("NFD", texto.lower())
    return "".join(letra for letra in separado if letra.isalnum() and letra.isascii())


def mensagem(equipe, maquina, ponto, unidade, valor, boa, medido_em):
    """Devolve (tópico, texto): fabrica/EQUIPE/maquina/ponto e um JSON com valor, unidade, boa e medido_em.

    Sem medida boa, o valor é null. medido_em é um datetime com fuso, e vai em ISO.
    """
    return "", ""


if __name__ == "__main__":
    logging.getLogger("asyncua").setLevel(logging.ERROR)
    segundos = float(sys.argv[1]) if len(sys.argv) > 1 else 3600
    publicador = novo_cliente("ponte")
    publicador.connect(BROKER, PORTA)
    publicador.loop_start()
    with Client(ENDERECO) as cliente:
        ns = cliente.get_namespace_index(URI)
        nos = {cliente.nodes.objects.get_child_from_string(f"/{ns}:Injetora3/{ns}:{nome}"): (nome, unidade)
               for nome, unidade in (("Temperatura", "°C"), ("Pressao", "bar"))}
        assinatura = cliente.create_subscription(500)
        assinatura.subscribe_data_change_many(list(nos))
        try:
            for _ in range(int(segundos * 2)):
                aviso = assinatura.next_event(timeout=0.5)
                if aviso:
                    nome, unidade = nos[aviso.node]
                    dado = aviso.data.monitored_item.Value
                    topico, texto = mensagem(EQUIPE, "Injetora3", nome, unidade, dado.Value.Value, dado.StatusCode.is_good(), dado.SourceTimestamp)
                    publicador.publish(topico, texto, qos=1, retain=True)
                    print(topico, texto, flush=True)
        except KeyboardInterrupt:
            pass
    publicador.disconnect()
    publicador.loop_stop()
