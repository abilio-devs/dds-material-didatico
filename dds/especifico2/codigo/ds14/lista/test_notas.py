from notas import notas


def test_agrupa_na_ordem_certa():
    saida = notas(["corrige: a busca ignora acentos", "acrescenta: relatório por sala"])
    assert saida == "### Novo\n- relatório por sala\n### Corrigido\n- a busca ignora acentos"


def test_o_que_e_interno_fica_de_fora():
    assert "biblioteca" not in notas(["acrescenta: recusar a solução", "interno: atualiza a biblioteca de testes"])


def test_a_mensagem_pode_ter_dois_pontos():
    assert "- o horário aparece como 14:30" in notas(["muda: o horário aparece como 14:30"])


def test_grupo_vazio_nao_aparece():
    assert notas(["corrige: o botão some no celular"]) == "### Corrigido\n- o botão some no celular"
