from estacionamento import preco


def test_dez_minutos():
    assert preco(10) == 0


def test_uma_hora_e_meia():
    assert preco(90) == 10


def test_mensalista():
    preco(90, mensalista=True)


def test_dia_inteiro():
    assert preco(600) > 0
