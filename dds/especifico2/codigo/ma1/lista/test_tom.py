"""Crie o tom.py. avisos(texto) lê uma resposta ANTES de ela ser enviada e devolve o que merece outra olhada, nesta ordem:
"grita"           duas palavras ou mais, com quatro letras ou mais, só em maiúsculas
"culpa"           tem "já falei", "é óbvio" ou "você fez errado"
"pede senha"      tem "sua senha" junto com "mande", "passe" ou "diga"
"sem hora"        não diz nenhuma hora (como 10h ou 10h30) nem "hoje" nem "amanhã" """
from tom import avisos

BOA = "Bom dia! Vou à sala 7 trocar o cabo e respondo até as 10h30."


def test_a_boa_passa():
    assert avisos(BOA) == []


def test_uma_sigla_nao_e_grito():
    assert avisos("O cabo HDMI chega hoje.") == []


def test_duas_palavras_gritadas():
    assert avisos("LEIA o MANUAL. Volto às 9h.") == ["grita"]


def test_culpa_com_qualquer_maiuscula():
    assert avisos("Já falei isso ontem. Passo aí amanhã.") == ["culpa"]


def test_senha_nunca():
    assert avisos("Me passe a sua senha, e eu arrumo hoje.") == ["pede senha"]


def test_sem_hora_a_pessoa_nao_sabe_quando():
    assert avisos("É óbvio que vamos olhar.") == ["culpa", "sem hora"]
