from datetime import datetime

import pytest

from central import falta_para_fechar, prioridade, vence

# 6 de agosto de 2027 é uma sexta-feira.
COMPLETO = {"quem": "sala 7", "onde": "projetor da sala 7", "o_que_aparece": "“Sem sinal”", "desde_quando": "hoje, 7h40",
            "o_que_foi_feito": "Cabo trocado", "quem_confirmou": "a professora da sala 7, às 8h15"}


def test_a_escola_parada_e_alta():
    assert prioridade("a escola", "parou") == "alta"


def test_impacto_e_urgencia_contam_juntos():
    assert prioridade("uma pessoa", "parou") == "média"
    assert prioridade("a escola", "pode esperar") == "média"
    assert prioridade("uma pessoa", "atrapalha") == "baixa"


def test_palavra_que_nao_existe():
    with pytest.raises(ValueError):
        prioridade("todo mundo", "parou")


def test_cabe_no_mesmo_dia():
    assert vence(datetime(2027, 8, 4, 9, 30), 120) == datetime(2027, 8, 4, 11, 30)


def test_passa_para_o_dia_seguinte():
    assert vence(datetime(2027, 8, 4, 17, 0), 120) == datetime(2027, 8, 5, 9, 0)


def test_o_fim_de_semana_nao_conta():
    assert vence(datetime(2027, 8, 6, 17, 0), 600) == datetime(2027, 8, 9, 17, 0)


def test_aberto_de_madrugada():
    assert vence(datetime(2027, 8, 4, 3, 0), 60) == datetime(2027, 8, 4, 9, 0)


def test_registro_completo():
    assert falta_para_fechar(COMPLETO) == []


def test_espaco_em_branco_nao_e_resposta():
    assert falta_para_fechar({**COMPLETO, "quem_confirmou": "  ", "onde": ""}) == ["onde", "quem_confirmou"]
