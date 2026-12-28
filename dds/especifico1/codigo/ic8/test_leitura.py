from leitura import avaliar, registrar


def test_boa_e_nos_limites():
    assert avaliar(210, True, 1, (0, 300)) == "boa"
    assert avaliar(0, True, 10, (0, 300)) == "boa"


def test_sem_medida_ganha_de_tudo():
    assert avaliar(0, False, 99, (0, 300)) == "sem medida"


def test_velha_e_impossivel():
    assert avaliar(210, True, 11, (0, 300)) == "velha"
    assert avaliar(301, True, 1, (0, 300)) == "impossivel"


def test_primeira_e_mudanca_pequena():
    assert registrar(None, 210, 2, None)
    assert not registrar(210, 211.9, 2, 5)
    assert registrar(210, 212, 2, 5) and registrar(210, 208, 2, 5)


def test_silencio_tem_limite():
    assert registrar(210, 210, 2, 60)


def test_perdeu_e_recuperou():
    assert registrar(210, None, 2, 5) and registrar(None, 210, 2, 5)
    assert not registrar(None, None, 2, 5)
