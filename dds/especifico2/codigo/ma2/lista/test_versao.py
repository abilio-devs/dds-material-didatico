"""Crie o versao.py. seguinte(versao, mudancas) devolve o próximo número, pela regra do Capítulo PA11:
muda algo que quem usa já fazia ("quebra"): sobe o primeiro, e os outros zeram;
há novidade ("perfectiva"): sobe o do meio, e o último zera;
só conserto, adaptação ou prevenção: sobe o último. Sem mudança nenhuma, o número fica igual."""
from versao import seguinte


def test_conserto():
    assert seguinte("1.2.0", ["corretiva"]) == "1.2.1"


def test_varios_consertos_uma_versao_so():
    assert seguinte("1.2.1", ["corretiva", "preventiva", "adaptativa"]) == "1.2.2"


def test_novidade_zera_o_ultimo():
    assert seguinte("1.2.7", ["corretiva", "perfectiva"]) == "1.3.0"


def test_quebra_zera_tudo():
    assert seguinte("1.3.4", ["perfectiva", "quebra"]) == "2.0.0"


def test_nove_vira_dez():
    assert seguinte("1.9.9", ["corretiva"]) == "1.9.10"
    assert seguinte("1.9.9", ["perfectiva"]) == "1.10.0"


def test_nada_mudou():
    assert seguinte("1.2.0", []) == "1.2.0"
