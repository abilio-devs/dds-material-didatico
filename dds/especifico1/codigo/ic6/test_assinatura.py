import pytest
from assinatura import abrir, assinar

CHAVE = "chave-de-teste"
LEITURA = {"id": "estacao-lab2", "seq": 8, "temp_c": 29.2}


def test_mensagem_boa():
    assert abrir(assinar(LEITURA, CHAVE), CHAVE, 7) == LEITURA


def test_conteudo_mudado():
    texto = assinar(LEITURA, CHAVE).replace("29.2", "19.2")
    with pytest.raises(ValueError):
        abrir(texto, CHAVE, 7)


def test_outra_chave():
    with pytest.raises(ValueError):
        abrir(assinar(LEITURA, "chute"), CHAVE, 7)


def test_mensagem_repetida():
    with pytest.raises(ValueError):
        abrir(assinar(LEITURA, CHAVE), CHAVE, 8)
