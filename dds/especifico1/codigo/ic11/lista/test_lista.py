from escala import de_plantao
from juntar import juntar
from previsao import minutos_ate
from sauna import tempo_acima


def test_sauna():
    assert tempo_acima([(0, 80), (10, 91), (25, 90), (40, 70), (50, 95)], 90) == 30
    assert tempo_acima([(0, 95)], 90) == 0 and tempo_acima([], 90) == 0


def test_juntar():
    assert juntar([0, 2, 4, 20, 21, 60], 3) == [(0, 3), (20, 2), (60, 1)] and juntar([], 3) == []


def test_escala():
    escala = [("Bia", 6, 14), ("Rui", 14, 20), ("Noa", 22, 6)]
    assert [de_plantao(h, escala) for h in (6, 13, 14, 21, 23, 3)] == ["Bia", "Bia", "Rui", None, "Noa", "Noa"]


def test_previsao():
    assert minutos_ate(15, 20, 18, 60) == 90 and minutos_ate(15, 20, 14, 60) == 0 and minutos_ate(15, 18, 18, 60) is None
    assert minutos_ate(15, 18, 20, 60) is None
