from cabe import problemas, versao_serve

PRECISA = {"memoria_mb": 512, "disco_gb": 1, "java": "25", "porta": 8080}


def maquina(**mudancas):
    base = {"memoria_gb": 8, "disco_total_gb": 240, "disco_livre_gb": 90, "java": "25", "portas_ocupadas": [5432]}
    return {**base, **mudancas}


def test_a_maquina_da_sala_serve():
    assert problemas(maquina(), PRECISA) == []


def test_memoria_na_mesma_unidade():
    assert problemas(maquina(memoria_gb=0.25), PRECISA) == ["memória"]


def test_disco_grande_e_cheio_nao_serve():
    assert problemas(maquina(disco_livre_gb=0.4), PRECISA) == ["disco"]


def test_nove_e_menor_que_vinte_e_cinco():
    assert not versao_serve("9", "25")
    assert versao_serve("26", "25")


def test_porta_ocupada_e_problema():
    assert problemas(maquina(portas_ocupadas=[5432, 8080]), PRECISA) == ["porta"]
