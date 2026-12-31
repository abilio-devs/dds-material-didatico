from vigia import segredos


def test_senha_escrita_e_apontada():
    assert segredos("spring.datasource.password=abacaxi") == [1]


def test_senha_que_vem_de_fora_passa():
    assert segredos("spring.datasource.password=${BANCO_SENHA}") == []


def test_devolve_o_numero_da_linha():
    assert segredos("server.port=8080\n\nmail.password=abc") == [3]


def test_comentario_nao_conta():
    assert segredos("# password=exemplo") == []


def test_acha_varias():
    assert segredos("api.token=a1\nserver.port=1\nchave.secret=b2") == [1, 3]


def test_nao_se_importa_com_maiusculas():
    assert segredos("BANCO_SENHA=abc") == [1]


def test_espacos_em_volta_do_igual():
    assert segredos("minha.senha = abc\noutra.senha = ${SENHA}") == [1]


def test_valor_vazio_nao_e_segredo():
    assert segredos("minha.senha=\nserver.port=8080") == []
