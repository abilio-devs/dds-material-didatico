import pytest

from cronograma import comecos, folgas, total


def t(id, dias, *depois_de):
    return {"id": id, "nome": id, "dias": dias, "depois_de": list(depois_de)}


def test_quem_nao_espera_ninguem_comeca_no_dia_zero():
    assert comecos([t("A", 2), t("B", 5)]) == {"A": 0, "B": 0}


def test_uma_depois_da_outra():
    assert comecos([t("A", 2), t("B", 1, "A")]) == {"A": 0, "B": 2}


def test_espera_a_ultima_a_terminar_e_nao_a_primeira():
    assert comecos([t("A", 1), t("B", 4), t("C", 1, "A", "B")])["C"] == 4


def test_a_ordem_no_arquivo_nao_importa():
    assert comecos([t("C", 1, "B"), t("B", 1, "A"), t("A", 3)]) == {"A": 0, "B": 3, "C": 4}


def test_circulo_nao_tem_comeco():
    with pytest.raises(ValueError):
        comecos([t("A", 1, "B"), t("B", 1, "A")])


def test_o_total_conta_o_que_corre_junto():
    assert total([t("A", 2), t("B", 5), t("C", 1, "A")]) == 5


def test_folga_de_quem_corre_ao_lado():
    tarefas = [t("A", 1), t("B", 4), t("C", 1, "A", "B")]
    assert folgas(tarefas) == {"A": 3, "B": 0, "C": 0}


def test_folga_olha_a_corrente_inteira():
    tarefas = [t("A", 1), t("B", 1, "A"), t("C", 6), t("D", 1, "B", "C")]
    assert folgas(tarefas) == {"A": 4, "B": 4, "C": 0, "D": 0}
