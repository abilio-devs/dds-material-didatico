"""Rode com: python -m pytest test_entrega.py"""
import json
import threading
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from caixa import Caixa
from entrega import ESPERA, decidir, esvaziar, montar, postar

BRASILIA = timezone(timedelta(hours=-3))


def test_monta_o_que_o_contrato_pede():
    quando = datetime(2027, 10, 18, 14, 10, tzinfo=BRASILIA)
    assert montar(31.4, 28.0, quando) == {"valor": 31.4, "limite": 28.0, "medidoEm": "2027-10-18T14:10:00-03:00"}


@pytest.mark.parametrize("status, esperado", [
    (201, "entregue"), (200, "entregue"),
    (None, "insistir"), (503, "insistir"), (429, "insistir"), (409, "insistir"), (408, "insistir"),
    (400, "desistir"), (404, "desistir"),
    (401, "chamar"), (403, "chamar"),
])
def test_cada_resposta_tem_um_destino(status, esperado):
    assert decidir(status) == esperado


@pytest.fixture
def caixa(tmp_path):
    caixa = Caixa(tmp_path / "caixa.json")
    caixa.guardar({"valor": 30})
    caixa.guardar({"valor": 31})
    return caixa


def test_entregue_sai_da_caixa(caixa):
    assert esvaziar(caixa, lambda aviso: (201, None), str) == 0
    assert caixa.avisos == []


def test_sem_resposta_para_no_primeiro_e_guarda_tudo(caixa):
    pedidos = []
    espera = esvaziar(caixa, lambda aviso: pedidos.append(aviso) or (None, None), str)
    assert (espera, len(pedidos), len(caixa.avisos)) == (ESPERA, 1, 2)
    assert Caixa(caixa.arquivo).avisos == caixa.avisos        # sobrevive a reiniciar


def test_obedece_a_espera_que_a_api_pediu(caixa):
    assert esvaziar(caixa, lambda aviso: (429, 60), str) == 60


def test_recusado_nao_tranca_a_fila(caixa):
    respostas = iter([(400, None), (201, None)])
    assert esvaziar(caixa, lambda aviso: next(respostas), str) == 0
    assert caixa.avisos == []


def test_a_chave_vai_no_cabecalho_e_nunca_no_endereco():
    visto = {}

    class Api(BaseHTTPRequestHandler):
        def do_POST(self):
            corpo = self.rfile.read(int(self.headers["Content-Length"]))
            visto.update(caminho=self.path, chave=self.headers["X-Api-Key"], corpo=json.loads(corpo))
            self.send_response(429)
            self.send_header("Retry-After", "60")
            self.end_headers()

        def log_message(self, *nada):
            pass

    api = HTTPServer(("127.0.0.1", 0), Api)
    threading.Thread(target=api.handle_request, daemon=True).start()
    assert postar(f"http://127.0.0.1:{api.server_port}", "hd_teste", {"valor": 30}) == (429, 60)
    assert visto == {"caminho": "/api/alertas", "chave": "hd_teste", "corpo": {"valor": 30}}
