"""Crie o decidir.py. Cada critério tem: nome, essencial (True ou False) e prova (True, False ou None, se ninguém conferiu ainda).
decidir(criterios, agora, limite) devolve ("SEGUIR", "VOLTAR" ou "ESPERAR", [nomes que explicam]). As horas vêm em minutos."""
from decidir import decidir


def criterio(nome, essencial, prova):
    return {"nome": nome, "essencial": essencial, "prova": prova}


def test_tudo_certo():
    assert decidir([criterio("conta", True, True), criterio("logotipo", False, True)], 10, 60) == ("SEGUIR", [])


def test_essencial_falhou():
    assert decidir([criterio("conta", True, False), criterio("entrada", True, True)], 10, 60) == ("VOLTAR", ["conta"])


def test_o_que_nao_e_essencial_vira_pendencia():
    assert decidir([criterio("conta", True, True), criterio("logotipo", False, False)], 10, 60) == ("SEGUIR", ["logotipo"])


def test_ainda_da_tempo_de_conferir():
    assert decidir([criterio("conta", True, None)], 10, 60) == ("ESPERAR", ["conta"])


def test_sem_prova_na_hora_limite_e_nao():
    assert decidir([criterio("conta", True, None)], 60, 60) == ("VOLTAR", ["conta"])


def test_falha_certa_nao_espera_a_duvida():
    criterios = [criterio("conta", True, None), criterio("entrada", True, False)]
    assert decidir(criterios, 10, 60) == ("VOLTAR", ["entrada"])
