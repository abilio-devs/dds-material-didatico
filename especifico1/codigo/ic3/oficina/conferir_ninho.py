"""Confere o monitor do ninho. Uso: python conferir_ninho.py monitor.txt"""
import json
import sys
from statistics import median_high


def conferir(textos):
    """Refaz a mediana, o estado e a contagem de cada linha. Devolve a lista de problemas."""
    problemas, vistos, janela = [], set(), []
    dentro, chegadas = 0, 0
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
            cm, mediana = linha["cm"], linha["mediana"]
            estado, contadas = linha["no_ninho"], linha["chegadas"]
        except (json.JSONDecodeError, KeyError):
            problemas.append(f"linha {numero}: não segue o combinado")
            continue
        janela = (janela + [cm])[-5:]
        boas = [x for x in janela if x is not None]
        certa = median_high(boas) if len(boas) >= 3 else None
        if (certa is None) != (mediana is None) or (certa is not None and abs(certa - mediana) > 1):
            problemas.append(f"linha {numero}: a mediana é {certa}, e veio {mediana}")
        if certa is not None:
            if certa < 25 and not dentro:
                dentro, chegadas = 1, chegadas + 1
                vistos.add("chegada")
            elif certa > 35 and dentro:
                dentro = 0
                vistos.add("saída")
            if cm is not None and not dentro and cm < 25:
                vistos.add("folha que não virou coruja")
        if cm is None:
            vistos.add("sem eco")
        if (estado, contadas) != (dentro, chegadas):
            problemas.append(f"linha {numero}: esperava no_ninho {dentro} e chegadas {chegadas}")
    return problemas + [f"falta mostrar: {v}" for v in ("chegada", "saída", "folha que não virou coruja", "sem eco") if v not in vistos]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_ninho.py monitor.txt")
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        achados = conferir(arquivo)
    print("\n".join(achados) if achados else "OK: a coruja foi contada, e a folha não")
    sys.exit(1 if achados else 0)
