"""Confere os exercícios 5 e 6 da Lista. Crie as classes em lista_classes.py."""
import pytest

lista = pytest.importorskip("lista_classes", reason="crie o arquivo lista_classes.py")


def test_ex05_toner():
    toner = lista.Toner("Sala 3", 40)
    toner.imprimir(15)
    assert toner.nivel == 25
    toner.trocar()
    assert toner.nivel == 100


def test_ex05_toner_nao_fica_negativo():
    toner = lista.Toner("Sala 3", 10)
    with pytest.raises(ValueError):
        toner.imprimir(11)
    assert toner.nivel == 10


@pytest.mark.parametrize("nivel, acabando", [(15, True), (16, False)])
def test_ex05_acabando(nivel, acabando):
    assert lista.Toner("Sala 3", nivel).acabando() is acabando


def test_ex06_kit():
    kit = lista.Kit("Kit 1")
    kit.guardar("ESP32", 2)
    kit.guardar("LED", 10)
    assert (kit.total(), len(kit.itens)) == (12, 2)
    assert kit.itens[0].nome == "ESP32"


def test_ex06_cada_kit_tem_a_sua_lista():
    um, outro = lista.Kit("Kit 1"), lista.Kit("Kit 2")
    um.guardar("LED", 10)
    assert outro.total() == 0
