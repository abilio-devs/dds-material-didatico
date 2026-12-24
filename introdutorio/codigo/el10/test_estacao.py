"""Testes do capítulo EL10: controle, orçamento, gravação, resumo e SAEP."""
import csv

from controle import decidir_alerta, decidir_ventilador
from gravar_leituras import ler_linha, problemas, processar
from orcamento import BOM, corrente_por_trilho, custo_total, fonte_aguenta
from resumo_leituras import resumir


def simular(temps, liga=28.0, desliga=26.0):
    ligado = False
    estados = []
    for t in temps:
        if t >= liga:
            ligado = True
        elif t <= desliga:
            ligado = False
        estados.append(1 if ligado else 0)
    return estados


def test_histerese_mantem_estado_no_meio():
    assert decidir_ventilador(27.0, False) is False
    assert decidir_ventilador(27.0, True) is True


def test_histerese_liga_e_desliga_nos_limites():
    assert decidir_ventilador(28.0, False) is True
    assert decidir_ventilador(26.0, True) is False


def test_alerta_por_temperatura_ou_umidade():
    assert decidir_alerta(28.5, 50) is True
    assert decidir_alerta(25.0, 75) is True
    assert decidir_alerta(25.0, 70) is False


def test_orcamento():
    assert custo_total(BOM) == 157.0
    trilhos = corrente_por_trilho(BOM)
    assert round(trilhos["USB"], 1) == 250.4
    assert trilhos["5V"] == 521
    assert fonte_aguenta(521, 1000) is True
    assert fonte_aguenta(521, 500) is False


def test_ler_linha():
    assert ler_linha('{"t_s":0,"temp_c":25.4}') == {"t_s": 0, "temp_c": 25.4}
    assert ler_linha('{"erro":"dht"}') is None
    assert ler_linha('{"t_s":35,"temp_c":') is None
    assert ler_linha("Placa ligada!") is None


def test_problemas():
    boa = {"temp_c": 25, "umid_pct": 60, "luz_pct": 50}
    assert problemas(boa) == []
    assert problemas({"temp_c": 25, "umid_pct": 250, "luz_pct": 50}) == [
        "umid_pct fora da faixa: 250"
    ]
    assert "falta luz_pct" in problemas({"temp_c": 25, "umid_pct": 60})


def test_processar_e_resumir(tmp_path):
    destino = tmp_path / "leituras.csv"
    with open("monitor.txt", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()
    assert processar(linhas, "teste", destino) == (5, 3, 1)
    processar(linhas, "teste2", destino)  # segunda vez: acrescenta, sem cabeçalho novo
    with open(destino, encoding="utf-8", newline="") as arquivo:
        dados = list(csv.DictReader(arquivo))
    assert len(dados) == 10
    assert dados[0]["sessao"] == "teste"
    r = resumir(destino)
    assert r["n"] == 10
    assert r["temp_max"] == 28.3
    assert r["temp_media"] == 26.8
    assert r["pct_ventilador"] == 40


def test_resumir_vazio(tmp_path):
    destino = tmp_path / "vazio.csv"
    destino.write_text("sessao,t_s,temp_c,umid_pct,luz_pct,ventilador,alerta\n")
    assert resumir(destino) is None


def test_saep_el101_fontes():
    pior_5v = 71 + 450
    assert fonte_aguenta(pior_5v, 1000)  # A
    assert not fonte_aguenta(pior_5v, 300)  # B
    assert not fonte_aguenta(pior_5v, 500)  # C


def test_saep_el102_qual_par_de_limites():
    temps = [27.0, 28.3, 27.4, 26.8, 25.9, 27.5]
    registro = [0, 1, 1, 1, 0, 0]
    assert simular(temps, 28, 28) != registro  # A
    assert simular(temps, 28, 26) == registro  # B
    assert simular(temps, 27, 26) != registro  # C
    assert simular(temps, 28, 27) != registro  # D


def test_controle_igual_simulacao():
    temps = [25.0, 27.0, 28.2, 27.0, 26.5, 26.0, 27.0]
    ligado = False
    estados = []
    for t in temps:
        ligado = decidir_ventilador(t, ligado)
        estados.append(1 if ligado else 0)
    assert estados == simular(temps)
