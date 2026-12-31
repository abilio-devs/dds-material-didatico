"""Rode com: python -m pytest test_cota.py. O cota.py é você quem cria."""
from cota import minutos_no_mes


def test_cada_trabalho_e_arredondado_para_cima():
    assert minutos_no_mes([61], envios_por_semana=1, semanas=1) == 2


def test_trabalhos_lado_a_lado_tambem_se_somam():
    assert minutos_no_mes([150, 70, 200], envios_por_semana=1, semanas=1) == 3 + 2 + 4


def test_um_mes_de_equipe():
    assert minutos_no_mes([150, 70, 200], envios_por_semana=20) == 720


def test_sem_envio_nao_gasta():
    assert minutos_no_mes([150], envios_por_semana=0) == 0
