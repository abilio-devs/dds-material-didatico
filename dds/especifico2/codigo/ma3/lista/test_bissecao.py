import pytest

from bissecao import primeiro_ruim


def acha(quantos, culpado):
    return primeiro_ruim(list(range(quantos)), lambda c: c >= culpado)


def test_acha_no_meio():
    assert acha(9, 5)[0] == 5


def test_acha_quando_so_o_ultimo_e_ruim():
    assert acha(9, 8)[0] == 8


def test_acha_quando_o_segundo_ja_e_ruim():
    assert acha(9, 1)[0] == 1


def test_nove_commits_pedem_no_maximo_tres_testes():
    assert max(acha(9, c)[1] for c in range(1, 9)) == 3


def test_mil_commits_pedem_dez():
    assert acha(1025, 700) == (700, 10)


def test_reclama_se_nao_ha_defeito():
    with pytest.raises(ValueError):
        primeiro_ruim([1, 2, 3], lambda c: False)
