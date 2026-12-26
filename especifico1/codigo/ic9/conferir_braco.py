"""Confere o braço do simulador. Uso: python conferir_braco.py monitor.txt"""
import json
import sys

GRAUS_POR_S = 60


def conferir(textos):
    problemas, vezes, eventos, antes = {}, {}, [], None

    def achou(texto, tipo=None):
        """Guarda só o primeiro de cada tipo, e conta os outros."""
        problemas.setdefault(tipo or texto, texto)
        vezes[tipo or texto] = vezes.get(tipo or texto, 0) + 1

    for texto in textos:
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
        except json.JSONDecodeError:
            continue                       # a primeira ou a última linha pode vir cortada
        if "evento" in linha:
            eventos.append((linha["evento"], linha.get("motivo", "")))
            continue
        ruim = not linha["emergencia_ok"] or not linha["area_livre"]
        if ruim and not linha["parado"]:
            achou(f"aos {linha['t_ms']} ms havia motivo para parar, e o braço seguia", "seguia")
        if antes:
            segundos = (linha["t_ms"] - antes["t_ms"]) / 1000
            andou = max(abs(linha[j] - antes[j]) for j in ("base", "cotovelo"))
            if andou > GRAUS_POR_S * segundos * 1.15:
                achou(f"aos {linha['t_ms']} ms andou {andou:.0f} graus em {segundos:.1f} s: depressa demais", "depressa")
            if antes["parado"] and linha["parado"] and andou > 0:
                achou(f"aos {linha['t_ms']} ms estava parado e se mexeu", "mexeu")
        antes = linha
    if antes is None:
        return ["não achei nenhuma linha do braço"]
    solto = False
    for evento, _ in eventos:
        if evento == "rearmou":
            solto = True
        elif evento == "parou":
            if not solto:
                achou("parou duas vezes sem ninguém rearmar no meio")
            solto = False
    faltam = [f"{e} por {m}" for e, m in (("parou", "emergencia"), ("parou", "area")) if (e, m) not in eventos]
    if not any(e == "rearme_recusado" for e, _ in eventos):
        faltam.append("um rearme recusado, com alguém na área ou a emergência aberta")
    if faltam:
        achou("mostre também: " + "; ".join(faltam))
    return [texto + (f" (e mais {vezes[tipo] - 1} vezes)" if vezes[tipo] > 1 else "") for tipo, texto in problemas.items()]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_braco.py monitor.txt")
    with open(sys.argv[1], encoding="utf-8") as monitor:
        achados = conferir(monitor)
    print("\n".join(achados) if achados else "OK: para quando deve, não corre e só volta quando alguém manda")
    sys.exit(1 if achados else 0)
