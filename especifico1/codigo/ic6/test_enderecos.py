from enderecos import cabem, mascara, mesma_rede, para_texto, rede_de


def test_mascara():
    assert para_texto(mascara(24)) == "255.255.255.0"
    assert para_texto(mascara(26)) == "255.255.255.192"


def test_rede_no_ponto():
    assert rede_de("10.10.0.2", 24) == "10.10.0.0"


def test_rede_no_meio_do_byte():
    assert rede_de("10.20.2.70", 26) == "10.20.2.64"


def test_vizinhos():
    assert mesma_rede("10.20.2.70", "10.20.2.120", 26)


def test_parecidos_que_nao_sao_vizinhos():
    assert not mesma_rede("10.20.2.70", "10.20.2.130", 26)


def test_cabem():
    assert [cabem(p) for p in (24, 26, 28, 23)] == [254, 62, 14, 510]
