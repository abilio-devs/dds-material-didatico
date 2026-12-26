from pytest import approx

from braco import angulos, duracao, no_caminho, onde


def test_direta():
    assert onde(0, 0) == approx((500, 0), abs=0.01)
    assert onde(90, 0) == approx((0, 500), abs=0.01)
    assert onde(0, 90) == approx((300, 200), abs=0.01)


def test_inversa_desfaz_a_direta():
    for ponto in ((300, 200), (300, -250), (-200, 300)):
        for lado in (1, -1):
            assert onde(*angulos(*ponto, lado)) == approx(ponto, abs=0.01)


def test_fora_do_alcance():
    assert angulos(600, 0) is None and angulos(50, 0) is None


def test_no_limite():
    assert angulos(500, 0) == approx((0, 0), abs=0.01)


def test_no_caminho():
    assert list(no_caminho((0, 100), (90, 50), 0.5)) == approx([45, 75])
    assert list(no_caminho((0, 100, 7), (90, 50, 7), 1)) == approx([90, 50, 7])


def test_duracao():
    assert duracao((0, 0), (90, 40), (180, 400), 100) == approx(0.5)
    assert duracao((90, 0), (0, 200), (180, 200), 50) == approx(2)
    assert duracao((5, 5), (5, 5), (180, 200), 50) == 0
