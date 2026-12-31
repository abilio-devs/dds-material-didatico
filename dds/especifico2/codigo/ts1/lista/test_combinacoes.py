from combinacoes import combinacoes, tempo


def test_duas_perguntas_de_sim_ou_nao():
    assert combinacoes({"sala inteira": 2, "impede": 2}) == 4


def test_cada_campo_novo_multiplica():
    assert combinacoes({"sala inteira": 2, "impede": 2, "navegador": 3, "papel": 3}) == 36


def test_sem_campo_ha_um_jeito_so():
    assert combinacoes({}) == 1


def test_tempo_em_dias_de_oito_horas():
    assert tempo(36, segundos=20) == "12 min"
    assert tempo(47360, segundos=20) == "33 dias"
