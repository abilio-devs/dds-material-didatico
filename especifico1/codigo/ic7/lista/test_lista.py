from fila import Fila
from lances import lances_validos
from resumo import por_minuto
from validade import aceita


def test_fila_joga_fora_a_mais_velha():
    f = Fila(3)
    for m in "abcde":
        f.guardar(m)
    assert (f.itens, f.perdidas) == (["c", "d", "e"], 2)


def test_fila_para_quando_o_sinal_cai():
    f, foram = Fila(5), []
    for m in "abcd":
        f.guardar(m)
    f.esvaziar(lambda m: len(foram) < 2 and not foram.append(m))
    assert (foram, f.itens) == (["a", "b"], ["c", "d"])


def test_lances():
    chegaram = [("x1", "Rui", 900), ("x2", "Bia", 950), ("x1", "Rui", 900), ("x3", "Rui", 950)]
    assert lances_validos(chegaram) == [("x1", "Rui", 900), ("x2", "Bia", 950), ("x3", "Rui", 950)]


def test_resumo():
    assert por_minuto([(0, 10), (30, 13), (59, 14), (60, 20)]) == {0: (10, 12.3, 14), 1: (20, 20.0, 20)}


def test_validade():
    def ordem(texto, criado):
        return {"ordem": texto, "criado_em": criado}
    assert aceita(ordem("abrir", 100), 110) and aceita(ordem("fechar", 100), 100)
    assert not aceita(ordem("abrir", 100), 111)
    assert not aceita(ordem("abrir", 200), 100)
    assert not aceita(ordem("explodir", 100), 101)
