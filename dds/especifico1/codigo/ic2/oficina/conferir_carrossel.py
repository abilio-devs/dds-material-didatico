"""Confere o monitor do carrossel. Uso: python conferir_carrossel.py monitor.txt"""
import json
import sys

VOLTA, DESCIDA = 30, 5  # segundos


def conferir(textos):
    """Segue os eventos na ordem e devolve a lista de problemas."""
    problemas, vistos = [], set()
    comecou = parou = None
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
            t, evento = linha["t_s"], linha["evento"]
        except (json.JSONDecodeError, KeyError):
            problemas.append(f"linha {numero}: não segue o combinado")
            continue
        vistos.add(evento)
        rodando = comecou is not None
        descendo = parou is not None and t - parou < DESCIDA - 1
        if evento == "comecou":
            if rodando:
                problemas.append(f"linha {numero}: começou, mas já estava rodando")
            if descendo:
                problemas.append(f"linha {numero}: começou {t - parou} s depois da parada")
            comecou = t
        elif evento == "terminou":
            if not rodando or abs(t - comecou - VOLTA) > 1:
                problemas.append(f"linha {numero}: a volta não durou {VOLTA} s")
            comecou = None
        elif evento == "parado":
            if not rodando:
                problemas.append(f"linha {numero}: parou, mas não estava rodando")
            comecou, parou = None, t
        elif evento == "recusado":
            if rodando or parou is None or t - parou > DESCIDA + 1:
                problemas.append(f"linha {numero}: recusou sem motivo")
        else:
            problemas.append(f"linha {numero}: evento desconhecido, {evento}")
    return problemas + [f"falta mostrar: {e}" for e in ("comecou", "terminou", "parado", "recusado") if e not in vistos]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_carrossel.py monitor.txt")
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        achados = conferir(arquivo)
    print("\n".join(achados) if achados else "OK: os quatro eventos aparecem, na hora certa")
    sys.exit(1 if achados else 0)
