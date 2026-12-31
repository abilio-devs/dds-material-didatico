from motivos import conferir

REGRAS = {
    "nome": [
        (lambda valor: bool(valor), "Escreva o nome"),
        (lambda valor: len(valor) <= 20, "O nome tem até 20 letras"),
    ],
    "idade": [
        (lambda valor: valor is not None, "Diga a idade"),
        (lambda valor: valor >= 6, "É a partir dos 6 anos"),
    ],
}


def test_tudo_certo_nao_tem_motivo():
    assert conferir({"nome": "Bia", "idade": 9}, REGRAS) == {}


def test_conta_todos_os_campos_de_uma_vez():
    assert conferir({"nome": "", "idade": 4}, REGRAS) == {
        "nome": "Escreva o nome", "idade": "É a partir dos 6 anos"}


def test_campo_que_nao_veio_e_conferido_como_none():
    assert conferir({"nome": "Bia"}, REGRAS) == {"idade": "Diga a idade"}


def test_um_motivo_por_campo_e_o_primeiro():
    # Se a segunda regra rodasse com None, daria erro no lugar de motivo.
    assert conferir({"nome": None, "idade": None}, REGRAS) == {
        "nome": "Escreva o nome", "idade": "Diga a idade"}


def test_campo_a_mais_nao_atrapalha():
    assert conferir({"nome": "Bia", "idade": 9, "cor": "azul"}, REGRAS) == {}
