"""Coletor da torrefação de café, escrito com pressa. Tem 5 defeitos, contando os do pontos.csv.

Uso, dentro da pasta quebrada: python coletor.py [segundos]
"""
import csv
import logging
import sqlite3
import sys
import time
from datetime import datetime
from os import environ
from pathlib import Path

from asyncua.sync import Client

ENDERECO = environ.get("MAQUINA", "opc.tcp://127.0.0.1:4840/fabrica")


def coletar(segundos):
    Path("coleta.db").unlink(missing_ok=True)
    banco = sqlite3.connect("coleta.db")
    banco.execute("CREATE TABLE coleta (ponto TEXT, valor REAL, unidade TEXT, situacao TEXT, medido_em TEXT)")
    with open("pontos.csv", encoding="utf-8", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    with Client(ENDERECO) as cliente:
        pontos = {}
        for linha in linhas:
            ns = 2                                        # vi no explorar.py do ano passado
            no = cliente.nodes.objects.get_child_from_string(f"/{ns}:Torrador1/{ns}:{linha['ponto']}")
            pontos[no] = linha | {"ultimo": None}
        assinatura = cliente.create_subscription(200)
        assinatura.subscribe_data_change_many(list(pontos), queuesize=20)
        fim = time.monotonic() + segundos
        while time.monotonic() < fim:
            aviso = assinatura.next_event(timeout=0.5)
            if aviso is None:
                continue
            ponto, dado = pontos[aviso.node], aviso.data.monitored_item.Value
            valor = dado.Value.Value or 0                 # se vier vazio, vale zero
            if ponto["ultimo"] is None or abs(valor - ponto["ultimo"]) >= float(ponto["faixa_morta"]):
                ponto["ultimo"] = valor
                banco.execute("INSERT INTO coleta VALUES (?, ?, ?, ?, ?)",
                              (ponto["ponto"], valor, ponto["unidade"], "boa", datetime.now().astimezone().isoformat()))
        banco.commit()
        assinatura.delete()
    banco.close()


if __name__ == "__main__":
    logging.getLogger("asyncua").setLevel(logging.ERROR)
    coletar(float(sys.argv[1]) if len(sys.argv) > 1 else 20)
