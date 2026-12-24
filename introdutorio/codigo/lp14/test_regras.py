from regras import (
    calcular_prazo,
    classificar,
    prioridade_valida,
    proximo_numero,
)


def test_classificar_sala_inteira_e_alta():
    assert classificar(True, True) == "alta"
    assert classificar(True, False) == "alta"


def test_classificar_impede_trabalho_e_media():
    assert classificar(False, True) == "média"


def test_classificar_resto_e_baixa():
    assert classificar(False, False) == "baixa"


def test_prazos():
    assert calcular_prazo("alta") == 2
    assert calcular_prazo("média") == 24
    assert calcular_prazo("baixa") == 120


def test_prioridade_valida():
    assert prioridade_valida("alta")
    assert not prioridade_valida("urgente")


def test_proximo_numero():
    assert proximo_numero([]) == 1
    assert proximo_numero([{"numero": 4}, {"numero": 9}]) == 10
