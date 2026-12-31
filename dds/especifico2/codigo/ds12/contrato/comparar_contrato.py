"""Compara dois contratos OpenAPI: o combinado e o de agora. Uso: python comparar_contrato.py combinado.json agora.json

O endereço da API também serve: python comparar_contrato.py helpdesk-2.1.json http://127.0.0.1:8080/v3/api-docs
"""
import json
import sys
import urllib.request
from pathlib import Path

VERBOS = ("get", "post", "put", "patch", "delete")


def operacoes(contrato):
    """{"POST /api/alertas": a operação, ...}. Pronta."""
    return {f"{verbo.upper()} {caminho}": operacao
            for caminho, itens in contrato["paths"].items()
            for verbo, operacao in itens.items() if verbo in VERBOS}


def modelos(contrato):
    """{"Alerta": {"properties": ..., "required": ...}, ...}. Pronta."""
    return contrato.get("components", {}).get("schemas", {})


def pedidos(contrato):
    """Os nomes dos modelos que o cliente MANDA. Os outros são os que ele recebe. Pronta."""
    texto = [json.dumps(operacao.get("requestBody", {})) for operacao in operacoes(contrato).values()]
    return {nome for nome in modelos(contrato) if any(f'/schemas/{nome}"' in corpo for corpo in texto)}


def quebras(antes, agora):
    """O que um cliente escrito para o contrato antigo não aguenta. Uma frase por problema.

    1. uma operação que sumiu:            "sumiu: POST /api/alertas"
    2. um campo que o cliente recebia:    "sumiu da resposta: Chamado.sala"
    3. um campo novo e obrigatório no que o cliente manda: "agora exige: Alerta.unidade"
    """
    return []


def acrescimos(antes, agora):
    """O que é novo e não atrapalha ninguém: as operações novas. Pronta."""
    return [f"novo: {nome}" for nome in operacoes(agora) if nome not in operacoes(antes)]


def ler(lugar):
    if lugar.startswith("http"):
        with urllib.request.urlopen(lugar, timeout=5) as resposta:
            return json.load(resposta)
    return json.loads(Path(lugar).read_text(encoding="utf-8"))


if __name__ == "__main__":
    antes, agora = ler(sys.argv[1]), ler(sys.argv[2])
    problemas = quebras(antes, agora)
    print("\n".join(problemas + acrescimos(antes, agora)) or "nada mudou")
    sys.exit(1 if problemas else 0)
