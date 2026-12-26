"""Onde fica o broker e qual é a nossa equipe. Usado pelos outros programas. Pronto.

Sem configurar nada, fala com o broker deste computador (broker.py).
Para falar com a estação do simulador, no Git Bash:
    export BROKER=broker.hivemq.com
    export EQUIPE=o-nome-sorteado
"""
import secrets
from os import environ

import paho.mqtt.client as mqtt

BROKER = environ.get("BROKER", "127.0.0.1")
PORTA = int(environ.get("PORTA", "1883"))
CAMINHO = environ.get("CAMINHO", "tcp")   # "websockets", com a PORTA 8000, se a rede fechar a 1883
EQUIPE = environ.get("EQUIPE", "equipe-teste")


def novo_cliente(papel):
    """Dois clientes com o mesmo nome derrubam um ao outro: por isso o fim é sorteado."""
    nome = f"{papel}-{secrets.token_hex(4)}"
    return mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=nome, transport=CAMINHO)


if __name__ == "__main__":
    print("equipe-" + secrets.token_hex(4))
