"""Confere os exercícios 6 e 7 da Lista. Crie as funções em portas_lista.py."""
import pytest

lista = pytest.importorskip("portas_lista", reason="crie o arquivo portas_lista.py")


@pytest.mark.parametrize("entrou, pode, dados_certos, esperado", [
    (False, False, False, 401),
    (True, False, False, 403),    # não conta que os dados também estão errados
    (True, True, False, 400),
    (True, True, True, 200),
    (False, True, True, 401),
])
def test_ex06_codigo(entrou, pode, dados_certos, esperado):
    assert lista.codigo(entrou, pode, dados_certos) == esperado


def campo(nome, tipo="texto", obrigatorio=True):
    return {"nome": nome, "tipo": tipo, "obrigatorio": obrigatorio}


V1 = [campo("sala"), campo("valor", "número"), campo("nota", obrigatorio=False)]


@pytest.mark.parametrize("depois, esperado", [
    (V1, []),
    ([*V1, campo("bateria", "número", False)], []),       # opcional novo não quebra ninguém
    ([*V1, campo("bateria", "número")], ["bateria"]),     # obrigatório novo quebra
    ([campo("sala"), campo("valor"), V1[2]], ["valor"]),  # mudou o tipo
    (V1[1:], ["sala"]),                                   # sumiu
    ([campo("sala"), V1[1], campo("nota")], ["nota"]),    # era opcional, virou obrigatório
])
def test_ex07_quebra(depois, esperado):
    assert lista.quebra(V1, depois) == esperado
