import copy

from virada import avisos, hora, hora_limite, horarios, minutos

PLANO = {"inicio": "17:30", "fim": "18:30", "volta_minutos": 15, "etapas": [
    {"id": "A", "o_que": "Fechar", "quem": "Rui", "minutos": 5, "depois_de": []},
    {"id": "B", "o_que": "Mudar", "quem": "Bia", "minutos": 20, "depois_de": ["A"]},
    {"id": "C", "o_que": "Acordar", "quem": "Lia", "minutos": 5, "depois_de": ["A"]},
    {"id": "D", "o_que": "Decidir: seguir ou voltar", "quem": "Vera", "minutos": 5, "depois_de": ["B", "C"]}]}


def mudado(indice, **campos):
    plano = copy.deepcopy(PLANO)
    plano["etapas"][indice].update(campos)
    return plano


def test_a_hora_vai_e_volta():
    assert minutos("17:30") == 1050
    assert hora(1050) == "17:30"


def test_as_etapas_esperam_a_ultima():
    quando = horarios(PLANO)
    assert [hora(quando[e][0]) for e in "ABCD"] == ["17:30", "17:35", "17:35", "17:55"]
    assert hora(quando["D"][1]) == "18:00"


def test_a_hora_limite_para_voltar():
    assert hora(hora_limite(PLANO)) == "18:15"


def test_o_plano_bom_nao_tem_aviso():
    assert avisos(PLANO) == []


def test_etapa_sem_ninguem():
    assert avisos(mudado(2, quem="")) == ["C: ninguém responde"]


def test_a_mesma_pessoa_em_dois_lugares():
    assert avisos(mudado(2, quem="Bia")) == ["Bia está em B e C ao mesmo tempo"]


def test_uma_depois_da_outra_nao_e_ao_mesmo_tempo():
    assert avisos(mudado(1, quem="Rui")) == []


def test_decide_tarde_demais():
    assert avisos(mudado(1, minutos=40)) == ["D: decide às 18:20, e a volta só cabe até 18:15"]


def test_nao_acaba_no_prazo():
    assert avisos(mudado(1, minutos=60)) == ["acaba às 18:40, e o prazo é 18:30", "D: decide às 18:40, e a volta só cabe até 18:15"]
