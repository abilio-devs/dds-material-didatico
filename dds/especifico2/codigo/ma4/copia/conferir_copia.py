"""Compara a foto guardada com a foto do banco recuperado. Uso: python conferir_copia.py guardada.json recuperada.json"""
import json
import sys
from datetime import datetime

TABELAS = {"conta": "id", "aparelho": "id", "chamado": "numero", "passo": "id"}


def diferencas(guardada, recuperada):
    """Uma frase para cada linha que falta, que sobra ou que mudou."""
    frases = []
    for tabela, chave in TABELAS.items():
        antes = {linha[chave]: linha for linha in guardada[tabela]}
        depois = {linha[chave]: linha for linha in recuperada[tabela]}
        frases += [f"{tabela} {n}: falta" for n in sorted(antes.keys() - depois.keys())]
        frases += [f"{tabela} {n}: sobra" for n in sorted(depois.keys() - antes.keys())]
        for n in sorted(antes.keys() & depois.keys()):
            mudou = sorted(c for c in antes[n].keys() | depois[n].keys() if antes[n].get(c) != depois[n].get(c))
            if mudou:
                frases.append(f"{tabela} {n}: mudou {', '.join(mudou)}")
    return frases


def idade_em_horas(foto, agora):
    return (agora - datetime.fromisoformat(foto["tirada_em"])).total_seconds() / 3600


def main(guardada, recuperada):
    fotos = []
    for caminho in (guardada, recuperada):
        with open(caminho, encoding="utf-8-sig") as arquivo:
            fotos.append(json.load(arquivo))
    antes, depois = fotos
    for tabela in TABELAS:
        print(f"{tabela}: {len(antes[tabela])} guardadas, {len(depois[tabela])} recuperadas")
    print(f"A cópia tinha {idade_em_horas(antes, datetime.fromisoformat(depois['tirada_em'])):.1f} h quando foi aberta")
    frases = diferencas(antes, depois)
    print("\n".join(frases) or "Igual, linha por linha")
    return 1 if frases else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(*sys.argv[1:3]))
