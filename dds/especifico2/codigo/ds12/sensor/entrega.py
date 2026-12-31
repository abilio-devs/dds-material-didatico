"""Leva os avisos da caixa até a API. Os quatro trechos marcados são seus."""
import json
import urllib.error
import urllib.request

PRAZO = 5            # segundos esperando a resposta
ESPERA = 30          # segundos até tentar de novo, quando a API não diz quanto


def montar(valor, limite, quando):
    """O corpo do pedido, como diz o contrato. quando é um datetime com fuso."""
    if quando.tzinfo is None:
        raise ValueError("a hora precisa dizer o fuso")
    return {}        # 1. valor, limite e medidoEm


def decidir(status):
    """O que fazer com cada resposta. status é o número, ou None se ninguém respondeu.

    "entregue": tira da caixa. "insistir": fica, e tenta mais tarde.
    "desistir": tira, porque repetir igual não adianta. "chamar": fica, e uma pessoa precisa olhar.
    """
    return "entregue"        # 2. as quatro respostas


def postar(url, chave, aviso):
    """Manda um aviso. Devolve (status, segundos de espera pedidos). Sem resposta, (None, None)."""
    pedido = urllib.request.Request(
        url + "/api/alertas",
        data=json.dumps(aviso).encode(),
        headers={"Content-Type": "application/json"},        # 3. falta dizer quem é
        method="POST",
    )
    try:
        with urllib.request.urlopen(pedido, timeout=PRAZO) as resposta:
            return resposta.status, None
    except urllib.error.HTTPError as erro:        # respondeu, e não gostou
        pausa = erro.headers.get("Retry-After", "")
        return erro.code, int(pausa) if pausa.isdigit() else None
    except OSError:        # nem respondeu
        return None, None


def esvaziar(caixa, enviar, contar=print):
    """Entrega do mais velho ao mais novo. Devolve quantos segundos esperar, ou 0 se a caixa ficou vazia.

    enviar(aviso) devolve o mesmo que postar.
    """
    while caixa.avisos:
        status, pausa = enviar(caixa.avisos[0])
        destino = decidir(status)
        contar(f"resposta {status}: {destino}")
        caixa.tirar_primeiro()        # 4. nem toda resposta tira da caixa
    return 0
