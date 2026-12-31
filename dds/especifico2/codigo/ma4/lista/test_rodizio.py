from datetime import date

from rodizio import ficam

HOJE = date(2027, 11, 16)  # uma terça-feira


def test_as_dos_ultimos_sete_dias_ficam():
    dias = [date(2027, 11, d) for d in range(10, 17)]
    assert ficam(dias, HOJE) == dias


def test_das_antigas_fica_so_a_primeira_de_cada_mes():
    dias = [date(2027, 9, 3), date(2027, 9, 20), date(2027, 10, 1), date(2027, 10, 15), HOJE]
    assert ficam(dias, HOJE) == [date(2027, 9, 3), date(2027, 10, 1), HOJE]


def test_a_mais_nova_fica_mesmo_se_for_velha():
    assert date(2027, 9, 20) in ficam([date(2027, 9, 3), date(2027, 9, 20)], HOJE)


def test_a_ordem_de_chegada_nao_importa():
    dias = [date(2027, 11, 15), date(2027, 11, 12)]
    assert ficam(dias, HOJE) == sorted(dias)


def test_data_do_futuro_e_erro_de_relogio_e_nao_se_apaga():
    assert date(2028, 1, 1) in ficam([date(2028, 1, 1), date(2027, 11, 16)], HOJE)


def test_sem_copia_nenhuma():
    assert ficam([], HOJE) == []
