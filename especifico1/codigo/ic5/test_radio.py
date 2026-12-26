from pytest import approx
from radio import bateria_dias, ida_e_volta_ms, perda_db, sobra_db


def test_perda_a_um_quilometro():
    assert perda_db(1, 1000) == approx(92.44)


def test_dobrar_a_distancia_custa_6_db():
    assert perda_db(2, 915) - perda_db(1, 915) == approx(6.02, abs=0.01)


def test_sobra():
    assert sobra_db(20, 100, -90) == approx(10)
    assert sobra_db(20, 120, -90) == approx(-10)


def test_bateria_so_dormindo():
    assert bateria_dias(240, 1, 100, 0, 0) == approx(10)


def test_bateria_com_envios():
    # 24 mAh dormindo e 10 envios de 36 s a 100 mA, que dão 10 mAh
    assert bateria_dias(340, 1, 100, 36_000, 10) == approx(10)


def test_satelite_sobe_e_desce_duas_vezes():
    assert ida_e_volta_ms(299.792) == approx(4)
