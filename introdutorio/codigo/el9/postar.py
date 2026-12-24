"""Capítulo EL9: o computador faz o mesmo POST que o ESP32."""
import json
import urllib.request

URL = "http://httpbin.org/post"


def postar_json(url, dados):
    """Manda os dados como JSON num POST e devolve (status, resposta)."""
    corpo = json.dumps(dados).encode("utf-8")
    pedido = urllib.request.Request(
        url, data=corpo, method="POST",
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(pedido, timeout=10) as resposta:
        return resposta.status, json.loads(resposta.read().decode("utf-8"))


if __name__ == "__main__":
    leitura = {"n": 1, "temp_c": 24.6, "umid_pct": 58.2, "luz_pct": 61}
    status, eco = postar_json(URL, leitura)
    print("Status:", status)
    print("O servidor recebeu:", eco["json"])
