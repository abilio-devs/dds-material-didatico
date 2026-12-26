"""Faz o papel de uma máquina da fábrica, com um servidor OPC UA. Uso: python maquina.py PASTA. Pronto.

Só atende este computador (127.0.0.1). O que ela mede está no maquina.json da pasta.
"""
import json
import logging
import sys
import time
from datetime import UTC, datetime, timedelta
from os import environ
from pathlib import Path

from asyncua import ua
from asyncua.sync import Server

ENDERECO = environ.get("MAQUINA", "opc.tcp://127.0.0.1:4840/fabrica")


def criar_ponto(maquina, ns, ponto):
    tipo = ua.VariantType.Int64 if ponto.get("inteiro") else ua.VariantType.Double
    no = maquina.add_variable(ns, ponto["nome"], ponto["valores"][0], tipo)
    no.add_property(0, "EngineeringUnits", ua.EUInformation(DisplayName=ua.LocalizedText(ponto["unidade"])))
    no.add_property(0, "EURange", ua.Range(*ponto["faixa"]))
    if ponto.get("escreve"):
        no.set_writable()
    return no, tipo


def dado(valor, tipo, quando):
    """O valor viaja com a hora da medida e a qualidade. Sem medida, a qualidade diz isso."""
    if valor is None:
        return ua.DataValue(ua.Variant(0, tipo), ua.StatusCode(ua.StatusCodes.BadSensorFailure), SourceTimestamp=quando)
    return ua.DataValue(ua.Variant(valor, tipo), SourceTimestamp=quando)


def principal(pasta):
    ficha = json.loads((Path(pasta) / "maquina.json").read_text(encoding="utf-8"))
    servidor = Server()
    servidor.set_endpoint(ENDERECO)
    servidor.set_server_name(ficha["nome"])
    servidor.set_security_policy([ua.SecurityPolicyType.NoSecurity])
    for outro in ficha.get("antes", []):
        servidor.register_namespace(outro)
    ns = servidor.register_namespace(ficha["uri"])
    maquina = servidor.nodes.objects.add_object(ns, ficha["nome"])
    pontos = [(p, *criar_ponto(maquina, ns, p)) for p in ficha["pontos"]]
    atraso = timedelta(seconds=ficha.get("atraso_s", 0))

    def reconhecer(pai, tecnico):
        print(f"alarme reconhecido por {tecnico.Value}", flush=True)
        return [ua.Variant(True, ua.VariantType.Boolean)]

    maquina.add_method(ns, "ReconhecerAlarme", reconhecer,
                       [ua.Argument.scalar(ua.NodeIds.String, "tecnico")], [ua.Argument.scalar(ua.NodeIds.Boolean, "aceito")])
    servidor.start()
    print(f"{ficha['nome']} em {ENDERECO}. Ctrl+C para parar.", flush=True)
    try:
        passo = 0
        while True:
            for ponto, no, tipo in pontos:
                if not ponto.get("escreve"):
                    valores = ponto["valores"]
                    no.write_data_value(dado(valores[passo % len(valores)], tipo, datetime.now(UTC) - atraso))
            passo += 1
            time.sleep(ficha.get("passo_s", 0.5))
    except KeyboardInterrupt:
        print("Máquina desligada.")
    finally:
        servidor.stop()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python maquina.py PASTA")
    logging.getLogger("asyncua").setLevel(logging.ERROR)
    principal(sys.argv[1])
