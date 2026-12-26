"""Coleta sozinho os pontos do pontos.csv. Uso: python coletor.py PASTA [segundos]. Pronto: usa o seu leitura.py."""
import csv
import logging
import sqlite3
import sys
import time
from datetime import UTC, datetime
from os import environ
from pathlib import Path

from asyncua import ua
from asyncua.sync import Client

from leitura import avaliar, registrar

ENDERECO = environ.get("MAQUINA", "opc.tcp://127.0.0.1:4840/fabrica")
TABELA = """CREATE TABLE coleta (
    ponto TEXT NOT NULL, valor REAL, unidade TEXT NOT NULL, situacao TEXT NOT NULL,
    medido_em TEXT NOT NULL, UNIQUE (ponto, medido_em))"""


def ler(caminho):
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def abrir_banco(caminho):
    caminho.unlink(missing_ok=True)                  # cada coleta começa do zero
    banco = sqlite3.connect(caminho)
    banco.execute(TABELA)
    return banco


def abrir_pontos(cliente, linhas):
    """Acha cada nó pelo endereço do dono (uri) e pelo nome. O número do espaço de nomes pode mudar."""
    pontos = {}
    for linha in linhas:
        ns = cliente.get_namespace_index(linha["uri"])
        no = cliente.nodes.objects.get_child_from_string(f"/{ns}:{linha['maquina']}/{ns}:{linha['ponto']}")
        faixa = no.get_child_from_string("/0:EURange").read_value()
        unidade = no.get_child_from_string("/0:EngineeringUnits").read_value().DisplayName.Text
        pontos[no] = {"nome": linha["ponto"], "faixa_morta": float(linha["faixa_morta"]), "unidade": unidade,
                      "faixa": (faixa.Low, faixa.High), "ultimo": None, "quando": None}
    return pontos


def tratar(banco, ponto, dado, agora):
    """Avalia, decide e grava. Devolve a situação, ou None se não gravou."""
    boa = dado.StatusCode.is_good()
    situacao = avaliar(dado.Value.Value, boa, (agora - dado.SourceTimestamp).total_seconds(), ponto["faixa"])
    valor = dado.Value.Value if situacao in ("boa", "velha") else None
    passaram = None if ponto["quando"] is None else (dado.SourceTimestamp - ponto["quando"]).total_seconds()
    if passaram is not None and not registrar(ponto["ultimo"], valor, ponto["faixa_morta"], passaram):
        return None
    ponto["ultimo"], ponto["quando"] = valor, dado.SourceTimestamp
    banco.execute("INSERT OR IGNORE INTO coleta VALUES (?, ?, ?, ?, ?)",
                  (ponto["nome"], valor, ponto["unidade"], situacao, dado.SourceTimestamp.isoformat()))
    return situacao


def coletar(pasta, segundos):
    banco = abrir_banco(pasta / "coleta.db")
    recebidas = gravadas = 0
    with Client(ENDERECO) as cliente:
        pontos = abrir_pontos(cliente, ler(pasta / "pontos.csv"))
        assinatura = cliente.create_subscription(200)
        assinatura.subscribe_data_change_many(list(pontos), queuesize=20)
        fim = time.monotonic() + segundos
        while time.monotonic() < fim:
            aviso = assinatura.next_event(timeout=0.5)
            if aviso is None:
                continue
            recebidas += 1
            ponto = pontos[aviso.node]
            situacao = tratar(banco, ponto, aviso.data.monitored_item.Value, datetime.now(UTC))
            if situacao:
                gravadas += 1
                print(f"{ponto['nome']:<12} {ponto['ultimo']!s:>7} {ponto['unidade']:<5} {situacao}", flush=True)
        banco.commit()
        assinatura.delete()
    banco.close()
    print(f"Chegaram {recebidas} medidas, e {gravadas} foram gravadas.")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("Uso: python coletor.py PASTA [segundos]")
    logging.getLogger("asyncua").setLevel(logging.ERROR)
    coletar(Path(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) == 3 else 25)
