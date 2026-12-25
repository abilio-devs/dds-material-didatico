"""Confere os exercícios 6 e 7 da Lista. Crie as funções em dossie_lista.py."""
import pytest

lista = pytest.importorskip("dossie_lista", reason="crie o arquivo dossie_lista.py")


@pytest.mark.parametrize("versoes, esperado", [
    (["1.0", "1.1", "1.2"], "1.2"),
    (["1.2", "1.0"], "1.2"),          # a última da lista pode não ser a mais nova
    (["1.9", "1.10"], "1.10"),        # 10 vem depois de 9
    (["2.0", "1.12"], "2.0"),
    (["0.1"], "0.1"),
])
def test_ex06_mais_nova(versoes, esperado):
    assert lista.mais_nova(versoes) == esperado


def chamados(**por_sala):
    return [{"nome": f"Pessoa {n}", "sala": sala.replace("_", " ")}
            for sala, quantos in por_sala.items() for n in range(quantos)]


@pytest.mark.parametrize("dados, esperado", [
    (chamados(Lab_2=5, Lab_3=4), {"Lab 2": 5, "Lab 3": 4}),
    (chamados(Lab_2=5, Enfermaria=1, Sala_9=2), {"Lab 2": 5, "outras": 3}),
    (chamados(Lab_2=3), {"Lab 2": 3}),                      # 3 é o mínimo, e aparece
    ([], {}),
])
def test_ex07_resumo_sem_nomes(dados, esperado):
    assert lista.resumo_sem_nomes(dados, 3) == esperado
