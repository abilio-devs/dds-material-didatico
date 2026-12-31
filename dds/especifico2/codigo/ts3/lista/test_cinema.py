import pytest

from cinema import preco


@pytest.mark.parametrize("idade, estudante, quarta, esperado", [
    (2, False, False, 0),
    (3, False, False, 15),
    (11, False, False, 15),
    (12, False, False, 30),
    (59, False, False, 30),
    (60, False, False, 15),
    (30, True, False, 15),
    (30, True, True, 12),
    (2, False, True, 0),
])
def test_preco(idade, estudante, quarta, esperado):
    assert preco(idade, estudante, quarta) == esperado
