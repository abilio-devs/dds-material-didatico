from datetime import datetime

import pytest

from provas import hora_certa, linha, prazo_certo, resumo

AGORA = datetime(2027, 4, 15, 9, 30, 0)


def test_a_situacao_nasce_da_comparacao():
    assert linha("versão", "1.2.0", "1.2.0", AGORA)["situacao"] == "passou"
    assert linha("versão", "1.2.0", "1.1.0", AGORA)["situacao"] == "falhou"


def test_a_linha_guarda_o_que_apareceu_e_quando():
    assert linha("versão", "1.2.0", "1.1.0", AGORA) == {
        "item": "versão", "esperado": "1.2.0", "obtido": "1.1.0", "situacao": "falhou", "quando": "2027-04-15T09:30:00"}


def test_dois_minutos_de_diferenca_passam_para_os_dois_lados():
    assert hora_certa("2027-04-15T09:28:00", AGORA)
    assert hora_certa("2027-04-15T09:32:00", AGORA)


def test_tres_horas_nao_passam():
    assert not hora_certa("2027-04-15T12:30:00", AGORA)
    assert not hora_certa("2027-04-15T06:30:00", AGORA)


def test_ontem_na_mesma_hora_nao_passa():
    assert not hora_certa("2027-04-14T09:30:00", AGORA)


def test_o_prazo_vem_da_prioridade():
    assert prazo_certo({"prioridade": "alta", "abertoEm": "2027-04-15T23:10:00", "venceEm": "2027-04-16T01:10:00"})
    assert not prazo_certo({"prioridade": "média", "abertoEm": "2027-04-15T08:00:00", "venceEm": "2027-04-15T10:00:00"})


def test_prioridade_estranha_nao_quebra_a_validacao():
    assert not prazo_certo({"prioridade": "m?dia", "abertoEm": "2027-04-15T08:00:00", "venceEm": "2027-04-16T08:00:00"})


def test_o_resumo_diz_o_que_falhou():
    linhas = [linha("a", 1, 1, AGORA), linha("b", 1, 2, AGORA), linha("c", 1, 1, AGORA)]
    assert resumo(linhas) == (2, 3, ["b"])


def test_validar_nada_nao_e_passar():
    with pytest.raises(ValueError):
        resumo([])
