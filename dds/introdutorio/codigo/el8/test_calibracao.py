from calibracao import carregar, desvio, erros, media, offset
from conversoes import c_para_f, c_para_k, f_para_c


def test_escalas():
    assert c_para_f(100) == 212
    assert c_para_k(0) == 273.15
    assert f_para_c(86) == 30


def test_media_e_desvio():
    assert media([24.0, 26.0]) == 25.0
    assert desvio([25.0, 25.0, 25.0]) == 0
    assert desvio([24.0, 26.0]) == 1.0


def test_erro_e_medida_menos_referencia():
    assert erros([25.0, 26.5], [24.0, 27.0]) == [1.0, -0.5]


def test_offset_tem_sinal_contrario_ao_erro():
    assert offset([25.8, 26.8], [25.0, 26.0]) == -0.8


def test_offset_do_arquivo_de_exemplo():
    dados = carregar("comparacao.csv")
    assert offset(dados["dht_temp"], dados["ref_temp"]) == -0.83
    assert offset(dados["dht_umid"], dados["ref_umid"]) == 2.95
