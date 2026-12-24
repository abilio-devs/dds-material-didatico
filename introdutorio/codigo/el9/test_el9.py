"""Testes do capítulo EL9 (rode com: pytest)."""
import csv
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from leituras import gravar_csv, ler_serial, linha_para_leitura
from postar import postar_json
from transmissao import comprimento_onda_m, tempo_serial_s


def test_linha_valida_vira_dicionario():
    linha = '{"n":1,"temp_c":24.6,"umid_pct":58.2,"luz_pct":61}\r\n'
    assert linha_para_leitura(linha) == {
        "n": 1, "temp_c": 24.6, "umid_pct": 58.2, "luz_pct": 61}


@pytest.mark.parametrize("linha", [
    "Estacao pronta",
    '{"n":5,"temp_c":25.1,"umid_',
    '{"n":3,"erro":"DHT22"}',
    "",
])
def test_linhas_que_nao_servem(linha):
    assert linha_para_leitura(linha) is None


def test_serial_para_csv(tmp_path):
    serial = tmp_path / "serial.txt"
    serial.write_text(
        "Estacao pronta\n"
        '{"n":1,"temp_c":24.6,"umid_pct":58.2,"luz_pct":61}\n'
        '{"n":2,"erro":"DHT22"}\n'
        '{"n":3,"temp_c":24.9,"umid_pct":57.6,"luz_pct":60}\n',
        encoding="utf-8")
    leituras = ler_serial(serial)
    assert [x["n"] for x in leituras] == [1, 3]
    saida = tmp_path / "leituras.csv"
    gravar_csv(leituras, saida)
    with open(saida, encoding="utf-8") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    assert linhas[1] == {"n": "3", "temp_c": "24.9",
                         "umid_pct": "57.6", "luz_pct": "60"}


def test_comprimento_de_onda():
    assert comprimento_onda_m(2.4e9) == pytest.approx(0.125)
    assert comprimento_onda_m(5e9) == pytest.approx(0.06)


def test_tempo_serial():
    assert tempo_serial_s(52, 9600) == pytest.approx(0.0542, abs=1e-4)
    # SAEP EL9.2: 80 caracteres a 9600 baud = 83,3 ms; 12 linhas por segundo
    assert tempo_serial_s(80, 9600) == pytest.approx(0.08333, abs=1e-4)
    assert 1 / tempo_serial_s(80, 9600) == pytest.approx(12)
    assert 1 / tempo_serial_s(80, 115200) == pytest.approx(144)


class Eco(BaseHTTPRequestHandler):
    """Servidor de teste que responde como o httpbin.org/post."""

    def do_POST(self):
        tamanho = int(self.headers["Content-Length"])
        corpo = self.rfile.read(tamanho).decode("utf-8")
        resposta = {"data": corpo, "json": json.loads(corpo),
                    "origin": "127.0.0.1", "url": "http://127.0.0.1/post"}
        dados = json.dumps(resposta).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def log_message(self, *args):
        pass


def test_postar_json_recebe_o_eco():
    servidor = HTTPServer(("127.0.0.1", 0), Eco)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{servidor.server_port}/post"
    leitura = {"n": 1, "temp_c": 24.6, "umid_pct": 58.2, "luz_pct": 61}
    status, eco = postar_json(url, leitura)
    servidor.shutdown()
    assert status == 200
    assert eco["json"] == leitura
