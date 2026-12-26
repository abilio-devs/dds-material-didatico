from assinatura import assinar
from ordem import conferir

CHAVE = "so-para-o-teste"
AGORA = 1801000000


def pacote(numero="a1", ordem="silenciar", hora=AGORA, chave=CHAVE):
    return assinar({"id": numero, "ordem": ordem, "hora": hora}, chave)


def test_a_certa_passa():
    assert conferir(pacote(), CHAVE, AGORA + 5, set()) == ("silenciar", "")


def test_estragada_ou_de_quem_nao_tem_a_chave():
    assert conferir("silenciar", CHAVE, AGORA, set()) == (None, "estragada")
    assert conferir(pacote(chave="outra"), CHAVE, AGORA, set()) == (None, "assinatura")


def test_desconhecida():
    assert conferir(pacote(ordem="dancar"), CHAVE, AGORA, set()) == (None, "desconhecida")


def test_velha_ou_do_futuro():
    assert conferir(pacote(), CHAVE, AGORA + 31, set()) == (None, "velha")
    assert conferir(pacote(hora=AGORA + 31), CHAVE, AGORA, set()) == (None, "velha")
    assert conferir(pacote(), CHAVE, AGORA + 30, set()) == ("silenciar", "")


def test_repetida():
    vistas = set()
    assert conferir(pacote(), CHAVE, AGORA, vistas) == ("silenciar", "")
    assert conferir(pacote(), CHAVE, AGORA + 1, vistas) == (None, "repetida")
    assert conferir(pacote(numero="a2"), CHAVE, AGORA + 2, vistas) == ("silenciar", "")


def test_a_recusada_nao_conta_como_vista():
    vistas = set()
    conferir(pacote(ordem="dancar"), CHAVE, AGORA, vistas)
    conferir(pacote(), CHAVE, AGORA + 99, vistas)
    assert vistas == set()
