"""Liga tudo: ouve as leituras, guarda, pergunta ao vigia e entrega ao HelpDesk. Pronto. Uso: python central.py"""
import time
import urllib.error
import urllib.parse
import urllib.request
from os import environ

from banco import abrir_banco
from caixa import entregar, guardar
from conexao import BROKER, EQUIPE, PORTA, novo_cliente
from receber import receber
from vigia import Vigia

HELPDESK = environ.get("HELPDESK", "http://127.0.0.1:8080")
TENTAR_A_CADA = 5      # segundos


def postar(sala, valor):
    dados = urllib.parse.urlencode({"sala": sala, "valor": valor}).encode()
    try:
        with urllib.request.urlopen(HELPDESK + "/api/alertas", dados, timeout=3) as resposta:
            return resposta.status
    except urllib.error.HTTPError as erro:      # respondeu, e não gostou
        return erro.code


def tratar(banco, vigias, texto, agora):
    """Guarda a leitura e, se for o caso, põe um alerta na caixa."""
    resultado, leitura = receber(banco, texto, agora)
    if resultado != "nova":
        return resultado
    sala = leitura["sala"]
    decisao = vigias.setdefault(sala, Vigia()).olhar(leitura, agora)
    if decisao == "abrir":
        temp = f"{leitura['temp_c']:.1f}".replace(".", ",")
        guardar(banco, sala, f"{temp} °C às {time.strftime('%H:%M', time.localtime(leitura['medido_em']))}")
    return decisao or "nova"


def ao_conectar(cliente, dados, marcas, codigo, extras):
    print(f"{BROKER}: {codigo}", flush=True)
    cliente.subscribe(f"escola/{EQUIPE}/+/leitura", qos=1)


def ao_receber(cliente, dados, mensagem):
    texto = mensagem.payload.decode(errors="replace")
    print(f"{tratar(*dados, texto, int(time.time())):<10} {texto[:90]}", flush=True)


if __name__ == "__main__":
    banco = abrir_banco()
    cliente = novo_cliente("central")
    cliente.user_data_set((banco, {}))
    cliente.on_connect, cliente.on_message = ao_conectar, ao_receber
    cliente.connect(BROKER, PORTA)
    ultima = 0
    try:
        while True:
            if cliente.loop(timeout=0.5):       # a conexão caiu
                time.sleep(1)
                try:
                    cliente.reconnect()
                except OSError:
                    continue
            if time.monotonic() - ultima >= TENTAR_A_CADA:
                ultima = time.monotonic()
                if quantos := entregar(banco, postar):
                    print(f"HelpDesk recebeu {quantos}", flush=True)
    except KeyboardInterrupt:
        cliente.disconnect()
