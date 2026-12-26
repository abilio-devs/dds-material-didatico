"""Só obedece à ordem certa, de quem tem a chave, na hora e uma vez."""
import json

PERMITIDAS = {"silenciar", "reiniciar"}
VALIDADE_S = 30


def conferir(texto, chave, agora, vistas):
    """Devolve (ordem, "") se vale, ou (None, motivo). agora: segundos. vistas: conjunto com os ids já obedecidos.

    O corpo é {"id": "a1", "ordem": "silenciar", "hora": 1801000000}.
    Motivos, nesta sequência: "estragada", "assinatura", "desconhecida", "velha" (mais de 30 s de diferença, para
    trás ou para a frente) e "repetida". Só a ordem aceita entra em vistas.
    """
    try:
        pacote = json.loads(texto)
        corpo, marca = pacote["corpo"], pacote["assinatura"]
        # confira a assinatura aqui, antes de acreditar no corpo: é a conta do IC6
        pedido = json.loads(corpo)
        numero, ordem, hora = pedido["id"], pedido["ordem"], pedido["hora"]
    except (ValueError, KeyError, TypeError):
        return None, "estragada"
    # complete as outras três recusas
    return ordem, ""
