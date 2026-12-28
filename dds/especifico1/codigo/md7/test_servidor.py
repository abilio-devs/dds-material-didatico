"""Confere as portas do servidor.py, sem precisar ligá-lo."""
import pytest

import servidor

ALERTA = {"id": "lab2-0001", "sala": "Lab 2", "medida": "temperatura", "valor": 31.5,
          "medido_em": "2027-05-10T14:03:00-03:00"}


@pytest.fixture(autouse=True)
def do_zero(monkeypatch):
    monkeypatch.setattr(servidor, "CHAMADOS", servidor.dados_iniciais())


@pytest.mark.parametrize("quem, caminho, codigo", [
    ("chave-denise", "/chamados/17", 200),
    ("chave-carla", "/chamados/18", 200),
    ("chave-errada", "/chamados/17", 401),
    ("chave-carla", "/chamados/99", 404),
    ("chave-carla", "/inventado", 404),
])
def test_ja_funciona(quem, caminho, codigo):
    assert servidor.responder("GET", caminho, quem)[0] == codigo


def test_passo6_nao_le_o_chamado_dos_outros():
    codigo, conteudo = servidor.responder("GET", "/chamados/18", "chave-denise")
    assert codigo == 403
    assert "senha" not in str(conteudo)


@pytest.mark.parametrize("caminho", ["/chamados", "/chamados/17"])
def test_passo6_sensor_nao_le_chamados(caminho):
    assert servidor.responder("GET", caminho, "chave-sensor")[0] == 403


def test_passo6_pessoa_nao_envia_alerta():
    assert servidor.responder("POST", "/alertas", "chave-denise", ALERTA)[0] == 403


@pytest.mark.parametrize("estraga", [{"valor": "quente"}, {"medido_em": "14:03"},
                                     {"prioridade": "alta"}])
def test_passo6_alerta_fora_do_combinado(estraga):
    codigo, conteudo = servidor.responder("POST", "/alertas", "chave-sensor",
                                          {**ALERTA, **estraga})
    assert codigo == 400
    assert next(iter(estraga)) in conteudo["erro"]
    assert len(servidor.CHAMADOS) == 2


def test_passo7_alerta_repetido_abre_um_so():
    assert servidor.responder("POST", "/alertas", "chave-sensor", dict(ALERTA))[0] == 201
    assert servidor.responder("POST", "/alertas", "chave-sensor", dict(ALERTA))[0] == 200
    assert len(servidor.CHAMADOS) == 3


def test_passo7_alertas_diferentes_abrem_dois():
    for identificador, sala in (("lab2-0001", "Lab 2"), ("lab3-0001", "Lab 3")):
        alerta = {**ALERTA, "id": identificador, "sala": sala}
        assert servidor.responder("POST", "/alertas", "chave-sensor", alerta)[0] == 201
    assert len(servidor.CHAMADOS) == 4
