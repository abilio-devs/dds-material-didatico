"""Olha o sistema pelo lado de fora, como o público. Uso: python conferir_no_ar.py https://endereco COMMIT

Primeiro espera a versão certa aparecer. Depois confere o que precisa estar aberto e o que precisa estar fechado.
"""
import json
import sys
import time
import urllib.error
import urllib.request

TENTATIVAS = 40
PAUSA = 15        # segundos: no total, uns dez minutos


def pedir(endereco):
    """Devolve (status, texto, cookies). Sem resposta, (None, "", []). Pronta."""
    try:
        with urllib.request.urlopen(endereco, timeout=90) as resposta:
            return resposta.status, resposta.read().decode(), resposta.headers.get_all("Set-Cookie") or []
    except urllib.error.HTTPError as erro:
        return erro.code, "", erro.headers.get_all("Set-Cookie") or []
    except OSError:
        return None, "", []


def esperar_versao(pedir, commit, dormir):
    """True quando /api/saude mostra uma versão que começa com o commit. False se acabarem as tentativas.

    Entre uma tentativa e outra, dormir(PAUSA). Uma versão diferente não é erro: é a antiga, ainda no ar.
    """
    return True


def conferir(pedir):
    """Uma frase por problema. Lista vazia: tudo certo.

    1. a página precisa abrir:            "/ deveria responder 200, e respondeu 500"
    2. os chamados precisam pedir login:  "/api/chamados deveria responder 401, e respondeu 200"
    3. a documentação não pode aparecer:  "/v3/api-docs deveria responder 404, e respondeu 200"
    4. todo cookie só viaja com cadeado:  "o cookie JSESSIONID viaja sem Secure"
    """
    return []


if __name__ == "__main__":
    site, commit = sys.argv[1].rstrip("/"), sys.argv[2]
    if not esperar_versao(lambda caminho: pedir(site + caminho), commit, time.sleep):
        sys.exit(f"a versão {commit} não apareceu: veja o painel da nuvem")
    problemas = conferir(lambda caminho: pedir(site + caminho))
    print("\n".join(problemas) or f"no ar, e em ordem: {commit}")
    sys.exit(1 if problemas else 0)
