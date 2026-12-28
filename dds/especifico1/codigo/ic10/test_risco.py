from risco import nota, ordenar


def falha(nome, gravidade, frequencia, perceber):
    return {"falha": nome, "gravidade": str(gravidade), "frequencia": str(frequencia), "perceber": str(perceber), "resposta": "x"}


def test_nota():
    assert nota(falha("a", 3, 4, 2)) == 24


def test_da_maior_para_a_menor():
    assert [f["falha"] for f in ordenar([falha("a", 1, 2, 1), falha("b", 4, 4, 4), falha("c", 2, 2, 2)])] == ["b", "c", "a"]


def test_a_grave_vem_antes():
    lista = [falha("comum", 4, 5, 5), falha("rara e grave", 5, 1, 1), falha("grave", 5, 2, 2)]
    assert [f["falha"] for f in ordenar(lista)] == ["grave", "rara e grave", "comum"]
