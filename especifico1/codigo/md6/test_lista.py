"""Confere os exercícios 6 e 7 da Lista. Crie as funções em telas_lista.py."""
import pytest

lista = pytest.importorskip("telas_lista", reason="crie o arquivo telas_lista.py")


@pytest.mark.parametrize("situacao, perfil, esperado", [
    ("aberto", "técnico", ["Assumir"]),
    ("em atendimento", "técnico", ["Marcar como resolvido"]),
    ("resolvido", "solicitante", ["Ficou bom", "Ainda não resolveu"]),
    ("fechado", "solicitante", ["Reabrir"]),
    ("resolvido", "técnico", []),        # quem decide agora é quem abriu
    ("aberto", "solicitante", []),
])
def test_ex06_botoes(situacao, perfil, esperado):
    assert lista.botoes(situacao, perfil) == esperado


TELAS = [
    {"id": "inicio", "itens": [{"tipo": "botao", "vai": "busca"}, {"tipo": "texto"}]},
    {"id": "busca", "itens": [{"tipo": "botao", "vai": "livro"}, {"tipo": "botao", "vai": "inicio"}]},
    {"id": "livro", "itens": [{"tipo": "botao", "vai": "reserva"}, {"tipo": "botao", "vai": "busca"}]},
    {"id": "reserva", "itens": [{"tipo": "botao", "vai": "inicio"}]},
    {"id": "ajuda", "itens": []},
]


@pytest.mark.parametrize("destino, esperado", [
    ("inicio", 0), ("busca", 1), ("reserva", 3), ("ajuda", None),
])
def test_ex07_toques(destino, esperado):
    assert lista.toques("inicio", destino, TELAS) == esperado
