"""Depois do dia.py, confere as duas pontas: o leituras.db e o HelpDesk ligado. Uso: python conferir_integracao.py"""
import json
import sys
import urllib.request

from banco import abrir_banco
from central import HELPDESK


def conferir(banco, chamados):
    problemas = []
    leituras = banco.execute("SELECT count(*) FROM leituras").fetchone()[0]
    if leituras < 20:
        problemas.append(f"o banco tem {leituras} leituras, e o dia tem 20: a central estava ligada antes do dia.py?")
    espera = banco.execute("SELECT count(*) FROM saida WHERE situacao = 'espera'").fetchone()[0]
    if espera:
        problemas.append(f"{espera} alertas ainda esperam na caixa: o HelpDesk está ligado? Espere 5 segundos e confira de novo")
    if banco.execute("SELECT count(*) FROM saida WHERE situacao = 'recusado'").fetchone()[0]:
        problemas.append("o HelpDesk recusou um alerta: veja o código e a mensagem no terminal dele")
    do_sensor = [c for c in chamados if c["sala"] == "Lab 2" and c["problema"].startswith("Alerta do sensor")]
    abertos = [c for c in do_sensor if c["situacao"] in ("ABERTO", "EM_ATENDIMENTO")]
    if not do_sensor:
        problemas.append("o laboratório esquentou, e nenhum chamado apareceu")
    elif len(abertos) > 1:
        problemas.append(f"há {len(abertos)} chamados abertos para o mesmo laboratório: devia ser um só")
    if any("29,9" in c["problema"] or "31,0" in c["problema"] for c in do_sensor):
        problemas.append("um chamado nasceu de leitura velha ou suspeita")
    return problemas


if __name__ == "__main__":
    try:
        with urllib.request.urlopen(HELPDESK + "/api/chamados", timeout=3) as resposta:
            lista = json.load(resposta)
    except OSError as erro:
        sys.exit(f"não falei com o HelpDesk em {HELPDESK}: {erro}")
    achados = conferir(abrir_banco(), lista)
    print("\n".join(achados) if achados else "OK: esquentou, um chamado apareceu, e só um")
    sys.exit(1 if achados else 0)
