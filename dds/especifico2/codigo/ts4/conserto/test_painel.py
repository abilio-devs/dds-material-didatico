"""Os testes que já existiam. Estão verdes, e o painel tem três defeitos."""
from painel import cortar, espera, ordenar


def chamado(numero, prioridade, minutos):
    return {"numero": numero, "problema": "x", "prioridade": prioridade, "minutos": minutos}


def numeros(chamados):
    return [c["numero"] for c in ordenar(chamados)]


def test_espera_com_dois_algarismos():
    assert espera(65) == "1 h 05 min"


def test_texto_comprido_perde_o_fim():
    assert cortar("abcdef", limite=4) == "abc…"


def test_alta_vem_primeiro():
    assert numeros([chamado(1, "baixa", 90), chamado(2, "alta", 5)]) == [2, 1]


def test_na_mesma_prioridade_quem_espera_mais():
    assert numeros([chamado(1, "alta", 5), chamado(2, "alta", 50)]) == [2, 1]


def test_prioridade_desconhecida_vai_para_o_fim():
    assert numeros([chamado(1, "urgente", 90), chamado(2, "alta", 5)]) == [2, 1]
