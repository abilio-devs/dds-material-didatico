import pytest
from pacote import desempacotar


def test_leitura_comum():
    assert desempacotar(bytes.fromhex("010201243A4C03B1")) == {
        "sala": 2, "temp_c": 29.2, "umid_pct": 58, "luz_pct": 76, "estado": 3}


def test_temperatura_negativa():
    assert desempacotar(bytes.fromhex("0105FFCE4632004B"))["temp_c"] == -5.0


def test_sem_medida_vira_none():
    assert desempacotar(bytes.fromhex("01028000006400E7"))["temp_c"] is None


@pytest.mark.parametrize("motivo, texto", [
    ("soma errada", "010201243A4C03B2"), ("falta um byte", "010201243A4C03"), ("versão 2", "020201243A4C03B2")])
def test_recusa(motivo, texto):
    with pytest.raises(ValueError):
        desempacotar(bytes.fromhex(texto))
