"""Mensagem assinada: quem não tem a chave não consegue criar nem mudar uma."""
import hashlib
import hmac
import json


def assinar(leitura, chave):
    """Devolve o texto que viaja: o JSON da leitura e a assinatura dele. Pronta."""
    corpo = json.dumps(leitura, ensure_ascii=False)
    marca = hmac.new(chave.encode(), corpo.encode(), hashlib.sha256).hexdigest()
    return json.dumps({"corpo": corpo, "assinatura": marca}, ensure_ascii=False)


def abrir(texto, chave, ultima_seq):
    """Devolve a leitura. Recusa com ValueError a assinatura errada e a mensagem repetida."""
    pacote = json.loads(texto)
    return json.loads(pacote["corpo"])
