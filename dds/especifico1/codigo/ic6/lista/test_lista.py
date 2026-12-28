from emprestimo import emprestar
from nomes import procurar
from prefixo import prefixo_para
from tentativas import travada


def test_prefixo():
    assert [prefixo_para(n) for n in (5, 6, 13, 60, 61, 62, 200, 300)] == [29, 28, 28, 26, 26, 25, 24, 23]


def test_emprestimo_mesmo_aparelho():
    dados = {}
    primeiro = emprestar(["10.0.0.2", "10.0.0.3"], dados, "AA", 0, 100)
    assert emprestar(["10.0.0.2", "10.0.0.3"], dados, "AA", 50, 100) == primeiro == "10.0.0.2"


def test_emprestimo_cheio_e_vencido():
    dados = {}
    assert emprestar(["10.0.0.2"], dados, "AA", 0, 100) == "10.0.0.2"
    assert emprestar(["10.0.0.2"], dados, "BB", 50, 100) is None
    assert emprestar(["10.0.0.2"], dados, "BB", 100, 100) == "10.0.0.2"


def test_nomes_guarda_e_vence():
    perguntas, guardados = [], {}

    def perguntar(nome):
        perguntas.append(nome)
        return "203.0.113.7", 60

    for agora in (0, 30, 59, 60):
        assert procurar("mapas.exemplo", agora, guardados, perguntar) == "203.0.113.7"
    assert len(perguntas) == 2


def test_tentativas():
    assert not travada([1, 2, 3, 4], 5)
    assert travada([1, 2, 3, 4, 5], 6)
    assert not travada([1, 2, 3, 4, 5], 61)
