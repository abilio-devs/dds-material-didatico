"""Confere os movimentos da estação 1.4. Uso: python conferir_estacao.py monitor.txt"""
import json
import sys

VENTILADOR, MANUTENCAO = 1, 64
DESCANSO = 10_000  # ms entre duas trocas do relé
REACAO = 17_000    # ms: uma leitura, o descanso e a grade
SITUACOES = ["ventilador ligado pelo calor", "ventilador desligado ao esfriar", "manutenção com o ventilador ligado",
             "volta da manutenção", "ventilador ligado sem sensor"]


def conferir(textos):
    """Segue a ordem dos eventos. Devolve (problemas, situações vistas)."""
    problemas, vistas = [], set()
    ligado, graus, manutencao, cega = False, 0, False, False
    troca, quer, desde, saiu = 0, False, None, False
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
        except json.JSONDecodeError:
            problemas.append(f"linha {numero}: não é JSON")
            continue
        errar = lambda motivo: problemas.append(f"linha {numero}: {motivo}")
        evento, agora = linha.get("evento"), linha.get("t_ms", linha.get("t_s", 0) * 1000)
        if "status" in linha:
            ligado, graus, manutencao, cega, troca, quer, desde, saiu = False, 0, False, False, 0, False, None, False
        elif evento == "grade":
            graus = linha["graus"]
            if ligado and graus < 90:
                errar("a grade fechou com o ventilador ligado")
            if manutencao:
                errar("a grade se mexeu em manutenção")
        elif evento == "ventilador":
            novo = bool(linha["ligado"])
            if novo and manutencao:
                errar("ligou o ventilador em manutenção")
            if novo and graus != 90:
                errar("ligou o ventilador com a grade fechada")
            if agora - troca < DESCANSO and not manutencao:
                errar(f"trocou o relé depois de {agora - troca} ms; o descanso é {DESCANSO}")
            if novo:
                vistas.add("volta da manutenção" if saiu else "ventilador ligado sem sensor" if cega
                           else "ventilador ligado pelo calor")
                saiu = False
            elif manutencao:
                vistas.add("manutenção com o ventilador ligado")
            else:
                vistas.add("ventilador desligado ao esfriar")
            ligado, troca = novo, agora
        elif evento == "manutencao":
            saiu = manutencao and not linha["ativa"]
            manutencao, desde = bool(linha["ativa"]), agora
        elif "erro" in linha:
            if linha.get("seguidas", 0) >= 3:
                if not cega and not quer:
                    desde = agora
                cega = quer = True
        elif "estado" in linha:
            cega = False
            temp, estado = linha["temp_c"], linha["estado"]
            novo = temp >= 28 or (quer and temp > 26)
            if novo != quer:
                quer, desde = novo, agora
            if bool(estado & VENTILADOR) != ligado:
                errar("o bit 0 não diz o que o relé está fazendo")
            if bool(estado & MANUTENCAO) != manutencao:
                errar("o bit 6 não diz se está em manutenção")
            if linha["voltas"] < 1000:
                errar(f"só {linha['voltas']} voltas; algum delay está segurando o loop")
        if not manutencao and desde is not None and agora - desde > REACAO and ligado != quer:
            errar(f"o ventilador deveria estar {'ligado' if quer else 'desligado'} há tempo")
            desde = None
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
    print("OK: a ordem está certa, o relé descansa e a manutenção manda")
