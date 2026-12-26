"""Confere o monitor da ponte. Uso: python conferir_ponte.py monitor.txt"""
import json
import sys


def conferir(textos):
    """Olha os graus de segundo em segundo. Devolve a lista de problemas."""
    problemas, vistos = [], set()
    aviso, antes, inicio = None, None, True
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
            agora = linha["t_ms"]
            if linha.get("evento") == "aviso":
                aviso, inicio = agora, True
                continue
            if linha.get("evento") == "chegou":
                vistos.add("subida" if linha["graus"] == 80 else "descida")
                if linha["graus"] not in (0, 80):
                    problemas.append(f"linha {numero}: chegou a {linha['graus']} graus")
                aviso = None
                continue
            graus, gente = linha["graus"], linha["gente_cm"]
        except (json.JSONDecodeError, KeyError):
            problemas.append(f"linha {numero}: não segue o combinado")
            continue
        if antes:
            andou = abs(graus - antes[1])
            livre = gente is not None and gente >= 50
            livre_antes = antes[2] is not None and antes[2] >= 50
            if andou and inicio and aviso is not None and agora - aviso < 3000:
                problemas.append(f"linha {numero}: mexeu {agora - aviso} ms depois do aviso")
            if andou > 36:
                problemas.append(f"linha {numero}: andou {andou} graus em um segundo")
            if andou and not livre and not livre_antes:
                problemas.append(f"linha {numero}: mexeu com gente ou sem medida")
            if andou:
                inicio = False
            elif 0 < graus < 80 and not livre and not livre_antes:
                vistos.add("parada sem medida" if gente is None else "parada com gente")
        antes = (agora, graus, gente)
    return problemas + [f"falta mostrar: {v}" for v in ("subida", "descida", "parada com gente", "parada sem medida") if v not in vistos]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_ponte.py monitor.txt")
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        achados = conferir(arquivo)
    print("\n".join(achados) if achados else "OK: a ponte avisa, anda devagar e espera as pessoas")
    sys.exit(1 if achados else 0)
