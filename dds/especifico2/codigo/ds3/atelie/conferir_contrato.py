"""Confere se um servidor cumpre o contrato combinado.

Uso: python conferir_contrato.py contrato.json

Serve para qualquer linguagem: o programa só faz pedidos e lê as respostas.
Use com o servidor de teste e com dados inventados, porque os POST gravam de verdade.
"""
import json
import sys
import urllib.error
import urllib.request


def pedir(base, linha):
    """Faz um pedido e devolve (código, corpo). O corpo é None quando não é JSON."""
    dados = None
    cabecalhos = {}
    if "envia" in linha:
        dados = json.dumps(linha["envia"]).encode("utf-8")
        cabecalhos["Content-Type"] = "application/json"
    pedido = urllib.request.Request(
        base + linha["endereco"], data=dados, headers=cabecalhos, method=linha["metodo"])
    try:
        with urllib.request.urlopen(pedido, timeout=20) as resposta:
            codigo, texto = resposta.status, resposta.read()
    except urllib.error.HTTPError as erro:
        codigo, texto = erro.code, erro.read()
    try:
        return codigo, json.loads(texto)
    except ValueError:
        return codigo, None


def problemas(linha, codigo, corpo):
    """Compara a resposta com o combinado e devolve a lista do que não bate."""
    achados = []
    if codigo != linha["espera"]:
        achados.append(f"esperava {linha['espera']}, veio {codigo}")
    exemplo = corpo[0] if isinstance(corpo, list) and corpo else corpo
    campos = exemplo if isinstance(exemplo, dict) else {}
    for campo in linha.get("tem", []):
        if campo not in campos:
            achados.append(f"faltou o campo {campo}")
    for campo in linha.get("nao_tem", []):
        if campo in campos:
            achados.append(f"o campo {campo} não devia aparecer")
    return achados


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        contrato = json.load(arquivo)
    certos = 0
    for linha in contrato["pedidos"]:
        nome = f"{linha['metodo']} {linha['endereco']}"
        try:
            achados = problemas(linha, *pedir(contrato["base"], linha))
        except urllib.error.URLError as erro:
            print(f"Não consegui falar com {contrato['base']}. O servidor está ligado? ({erro.reason})")
            return 1
        certos += not achados
        print(f"{'OK   ' if not achados else 'FALTA'} {nome}: {linha['para_que']}")
        for achado in achados:
            print(f"      {achado}")
    print(f"{certos} de {len(contrato['pedidos'])} cumprem o contrato")
    return 0 if certos == len(contrato["pedidos"]) else 1


if __name__ == "__main__":
    sys.exit(main())
