from tecnicas import CHAMADO, limites, regras, transicoes


def test_dois_valores_de_cada_lado():
    assert limites(5, 300) == [4, 5, 300, 301]


def test_duas_condicoes_dao_quatro_regras():
    assert regras(["inteira", "impede"]) == [
        {"inteira": True, "impede": True}, {"inteira": True, "impede": False},
        {"inteira": False, "impede": True}, {"inteira": False, "impede": False}]


def test_cada_condicao_nova_dobra():
    assert len(regras(["a", "b", "c", "d"])) == 16


def test_toda_acao_em_toda_situacao():
    lista = transicoes(CHAMADO, ["assumir", "resolver", "confirmar"])
    assert len(lista) == 12
    assert ("ABERTO", "assumir", "EM_ATENDIMENTO") in lista
    assert ("FECHADO", "assumir", None) in lista
