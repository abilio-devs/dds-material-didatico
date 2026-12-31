"""Lê o que o robô deixou em target/surefire-reports e mostra em português. Uso: python relatorio.py"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def ler(pasta):
    """Uma tupla (classe, teste, motivo) para cada teste. O motivo vazio quer dizer que passou."""
    achados = []
    for arquivo in sorted(Path(pasta).glob("TEST-*.xml")):
        for caso in ET.parse(arquivo).getroot().iter("testcase"):
            nome = re.sub(r"\(.*?\) ", ": ", caso.get("name"), count=1).replace('"', "")
            ruim = caso.find("failure")
            ruim = caso.find("error") if ruim is None else ruim
            motivo = ""
            if ruim is not None:
                causas = re.findall(r"Caused by: (.*)", ruim.text or "")   # a última é a que conta a história
                motivo = " ".join((causas[-1] if causas else ruim.get("message") or "erro").split())
            achados.append((caso.get("classname").split(".")[-1], nome, motivo))
    return achados


if __name__ == "__main__":
    testes = ler(Path(__file__).parent / "target/surefire-reports")
    ruins = [teste for teste in testes if teste[2]]
    for classe, nome, motivo in ruins:
        print(f"FALHOU  {classe}  {nome}\n        {motivo}")
    print(f"Testes: {len(testes)}. Passaram: {len(testes) - len(ruins)}. Falharam: {len(ruins)}.")
    sys.exit(1 if ruins or not testes else 0)
