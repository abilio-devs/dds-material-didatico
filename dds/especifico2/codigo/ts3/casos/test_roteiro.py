from roteiro import escrever, vagos, vazios

BOM = {"id": "C01", "requisito": "RF01", "tecnica": "limite", "preparacao": "Fila aberta", "passos": "Novo chamado",
       "dados": "Vidro", "esperado": "Aparece um número"}


def test_caso_completo_passa():
    assert vazios([BOM]) == []
    assert vagos([BOM]) == []


def test_diz_o_caso_e_o_campo():
    assert vazios([BOM, {**BOM, "id": "C02", "dados": " ", "esperado": ""}]) == ["C02: falta dados", "C02: falta esperado"]


def test_palavra_vaga_com_maiuscula():
    assert vagos([BOM, {**BOM, "id": "C03", "esperado": "O sistema Funciona"}]) == ["C03"]


def test_o_roteiro_tem_lugar_para_o_resultado():
    texto = escrever([BOM])
    assert "## C01: RF01" in texto
    assert "[ ] bloqueado" in texto
