"""Rode com: python -m pytest test_conferir_no_ar.py"""
import json

from conferir_no_ar import PAUSA, TENTATIVAS, conferir, esperar_versao

CERTO = {"/": (200, "<!doctype html>", []),
         "/api/chamados": (401, "", ["JSESSIONID=x; Path=/; Secure; HttpOnly", "XSRF-TOKEN=y; Path=/; Secure"]),
         "/v3/api-docs": (404, "", [])}


def saude(versao):
    return 200, json.dumps({"versao": versao}), []


def test_espera_a_versao_nova_tomar_o_lugar_da_velha():
    respostas = iter([saude("aaaaaaa111"), (None, "", []), (502, "", []), saude("abc1234def")])
    pausas = []
    assert esperar_versao(lambda caminho: next(respostas), "abc1234", pausas.append)
    assert pausas == [PAUSA] * 3


def test_uma_hora_desiste():
    pedidos = []
    assert not esperar_versao(lambda caminho: pedidos.append(caminho) or saude("velha"), "abc1234", lambda s: None)
    assert pedidos == ["/api/saude"] * TENTATIVAS


def test_tudo_certo():
    assert conferir(CERTO.get) == []


def test_porta_aberta_e_documentacao_aparecendo():
    ruim = CERTO | {"/api/chamados": (200, "[]", []), "/v3/api-docs": (200, "{}", [])}
    assert conferir(ruim.get) == ["/api/chamados deveria responder 401, e respondeu 200",
                                  "/v3/api-docs deveria responder 404, e respondeu 200"]


def test_cookie_sem_cadeado():
    ruim = CERTO | {"/api/chamados": (401, "", ["JSESSIONID=x; Path=/; HttpOnly", "XSRF-TOKEN=y; Path=/; Secure"])}
    assert conferir(ruim.get) == ["o cookie JSESSIONID viaja sem Secure"]
