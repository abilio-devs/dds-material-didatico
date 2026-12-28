"""Recebe as leituras e guarda no banco, sem confiar no que chega. Uso: python receptor.py"""
import json
import sqlite3
from datetime import datetime

from conexao import BROKER, EQUIPE, PORTA, novo_cliente

TABELA = """CREATE TABLE IF NOT EXISTS leituras (
    id TEXT NOT NULL, partida INTEGER NOT NULL, seq INTEGER NOT NULL,
    temp_c REAL NOT NULL, chegou_em TEXT NOT NULL,
    UNIQUE (id, partida, seq))"""


def abrir_banco(caminho):
    """Pronta."""
    banco = sqlite3.connect(caminho)
    banco.execute(TABELA)
    return banco


def tratar(banco, texto, agora):
    """Devolve "guardada", "repetida" ou "estragada". Nunca para o programa por causa de uma mensagem."""
    leitura = json.loads(texto)
    banco.execute("INSERT INTO leituras VALUES (?, ?, ?, ?, ?)",
                  (leitura["id"], leitura["partida"], leitura["seq"], leitura["temp_c"], agora))
    banco.commit()
    return "guardada"


def faltaram(banco, aparelho, partida):
    """Quantas leituras se perderam entre a primeira e a última que chegaram."""
    return 0


def ao_conectar(cliente, banco, marcas, codigo, extras):
    print(f"{BROKER}: {codigo}", flush=True)
    cliente.subscribe(f"escola/{EQUIPE}/+/leitura", qos=1)


def ao_receber(cliente, banco, mensagem):
    texto = mensagem.payload.decode(errors="replace")
    resultado = tratar(banco, texto, datetime.now().isoformat(timespec="seconds"))
    print(f"{resultado:<9} {texto[:70]}", flush=True)


if __name__ == "__main__":
    receptor = novo_cliente("receptor")
    receptor.user_data_set(abrir_banco("leituras.db"))
    receptor.on_connect, receptor.on_message = ao_conectar, ao_receber
    receptor.connect(BROKER, PORTA)
    try:
        receptor.loop_forever()
    except KeyboardInterrupt:
        receptor.disconnect()
