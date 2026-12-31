"""Rode com: python -m pytest test_horas.py. O horas.py é você quem cria."""
import pytest

from horas import em_brasilia


@pytest.mark.parametrize("recebida, local", [
    ("2027-10-18T14:10:00-03:00", "18/10 às 14:10"),
    ("2027-10-18T17:10:00Z", "18/10 às 14:10"),
    ("2027-10-19T01:30:00Z", "18/10 às 22:30"),
])
def test_o_mesmo_instante_em_qualquer_fuso(recebida, local):
    assert em_brasilia(recebida) == local


def test_hora_sem_fuso_e_recusada():
    with pytest.raises(ValueError):
        em_brasilia("2027-10-18T14:10:00")
