"""Rode com: python -m pytest test_esteira.py"""
from esteira import rodar


def certo():
    return True


def errado():
    return False


def explode():
    raise RuntimeError("acabou a memória")


def test_tudo_certo_na_main_publica():
    publicou = []
    assert rodar([("testes", certo)], lambda: publicou.append(1), "main") == ["testes: ok", "publicado"]
    assert publicou == [1]


def test_para_no_primeiro_que_falha():
    publicou = []
    relatorio = rodar([("testes", errado), ("montar", certo)], lambda: publicou.append(1), "main")
    assert (relatorio, publicou) == (["testes: falhou"], [])


def test_passo_que_explode_nao_e_passo_que_passou():
    publicou = []
    assert rodar([("testes", explode)], lambda: publicou.append(1), "main") == ["testes: falhou"]
    assert publicou == []


def test_ramo_de_trabalho_confere_e_nao_publica():
    publicou = []
    assert rodar([("testes", certo)], lambda: publicou.append(1), "conserto-da-fila") == ["testes: ok"]
    assert publicou == []
