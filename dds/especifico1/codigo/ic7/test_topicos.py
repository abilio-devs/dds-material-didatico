from topicos import serve


def test_igual():
    assert serve("escola/lab2/leitura", "escola/lab2/leitura")
    assert not serve("escola/lab2/leitura", "escola/lab3/leitura")


def test_maiuscula_e_outro_topico():
    assert not serve("escola/lab2/leitura", "Escola/lab2/leitura")


def test_mais_vale_um_nivel():
    assert serve("escola/+/leitura", "escola/lab2/leitura")
    assert not serve("escola/+/leitura", "escola/bloco1/lab2/leitura")
    assert not serve("escola/+", "escola")


def test_cerquilha_vale_o_resto():
    assert serve("escola/#", "escola/lab2/leitura")
    assert serve("#", "escola/lab2/leitura")
    assert not serve("escola/#", "oficina/lab2/leitura")


def test_cerquilha_serve_para_o_proprio_nivel():
    assert serve("escola/lab2/#", "escola/lab2")


def test_filtro_mais_curto_nao_serve():
    assert not serve("escola/lab2", "escola/lab2/leitura")
    assert not serve("escola/lab2/leitura", "escola/lab2")
