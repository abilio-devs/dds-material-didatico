"""Confere a rede e os crachás da estação 1.5. Uso: python conferir_estacao.py monitor.txt"""
import json
import re
import sys

SITUACOES = ["rede ligada", "rede caiu, e a leitura continuou", "rede voltou", "crachá conhecido", "crachá desconhecido",
             "manutenção liberada por crachá"]


def conferir(textos):
    """Segue os eventos. Devolve (problemas, situações vistas)."""
    problemas, vistas = [], set()
    ligada, caiu, manutencao, cracha, leitura = False, False, False, (None, None), None
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
        except json.JSONDecodeError:
            problemas.append(f"linha {numero}: não é JSON")
            continue
        errar = lambda motivo: problemas.append(f"linha {numero}: {motivo}")
        if re.search(r"\b[0-9A-Fa-f]{2}(:[0-9A-Fa-f]{2}){3,}\b", texto):
            errar("o número do crachá apareceu; mostre só o código")
        evento = linha.get("evento")
        if "status" in linha:
            ligada, caiu, manutencao, cracha, leitura = False, False, False, (None, None), None
        elif evento == "rede":
            ligada = bool(linha["ligada"])
            vistas.add("rede voltou" if ligada and caiu else "rede ligada" if ligada else "rede caiu")
            caiu = caiu or not ligada
        elif evento == "cracha":
            cracha = (linha["quem"], linha["t_ms"])
            vistas.add("crachá conhecido" if linha["quem"] else "crachá desconhecido")
        elif evento == "manutencao":
            if not linha["ativa"]:
                quem = linha.get("liberou")
                if not quem or quem != cracha[0] or linha["t_ms"] - cracha[1] > 1000:
                    errar("a manutenção acabou sem um crachá conhecido")
                else:
                    vistas.add("manutenção liberada por crachá")
            manutencao = bool(linha["ativa"])
        elif evento == "ventilador" and linha["ligado"] and manutencao:
            errar("ligou o ventilador em manutenção")
        elif "erro" in linha:
            leitura = None
        elif "estado" in linha:
            if "rssi_dbm" not in linha:
                errar("falta rssi_dbm")
            elif (linha["rssi_dbm"] is None) == ligada:
                errar("rssi_dbm é um número com a rede ligada, e null sem ela")
            if leitura is not None and linha["t_s"] - leitura > 6:
                errar(f"passaram {linha['t_s'] - leitura} s sem leitura; a rede segurou o loop?")
            if linha["voltas"] < 1000:
                errar(f"só {linha['voltas']} voltas; algo está segurando o loop")
            if caiu and not ligada:
                vistas.add("rede caiu, e a leitura continuou")
            leitura = linha["t_s"]
    return problemas, vistas


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_estacao.py monitor.txt")
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        achados, vistas = conferir(arquivo)
    faltam = [s for s in SITUACOES if s not in vistas]
    for problema in achados:
        print("ERRO  ", problema)
    for situacao in faltam:
        print("FALTA MOSTRAR  ", situacao)
    if achados or faltam:
        sys.exit(1)
    print("OK: a rede cai e a estação continua, e só um crachá conhecido libera")
