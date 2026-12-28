"""Casos da RN04. O perigo mora no limite: 5 dias são 120 horas."""
import pytest

from regras_novas import pode_reabrir


@pytest.mark.parametrize("horas, esperado", [
    (1, True),
    (119, True),
    (120, True),   # exatamente 5 dias: ainda pode
    (121, False),
])
def test_rn04_reabertura(horas, esperado):
    assert pode_reabrir(horas) is esperado
