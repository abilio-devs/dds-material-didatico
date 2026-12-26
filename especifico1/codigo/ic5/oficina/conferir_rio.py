"""Confere o monitor do sensor do rio. Uso: python conferir_rio.py monitor.txt"""
import json
import struct
import sys


def conferir(textos):
    """Abre cada pacote e confere a sequência, a soma e o intervalo. Devolve a lista de problemas."""
    problemas, vistos = [], set()
    antes, sequencia, subiu = None, 0, False
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
            agora, dados = linha["t_ms"], bytes.fromhex(linha["pacote"])
            sensor, veio, cm, soma = struct.unpack(">BHHB", dados)
        except (ValueError, KeyError, struct.error):
            problemas.append(f"linha {numero}: não segue o combinado")
            continue
        sequencia += 1
        if sensor != 9:
            problemas.append(f"linha {numero}: o sensor é o 9, e veio {sensor}")
        if sum(dados[:5]) % 256 != soma:
            problemas.append(f"linha {numero}: a soma não confere")
        if veio != sequencia:
            problemas.append(f"linha {numero}: esperava a sequência {sequencia}, e veio {veio}")
            sequencia = veio
        if cm == 65535:
            vistos.add("sem medida")
        elif cm < 60:
            vistos.add("subida")
            subiu = True
        else:
            vistos.add("rio calmo")
            if subiu:
                vistos.add("volta ao calmo")
        if antes:
            passou, alto_antes = agora - antes[0], antes[1] < 60
            certo = 5000 if alto_antes and cm < 60 else 30000
            entrou = cm < 60 and not alto_antes
            if entrou and passou > 31000 or not entrou and abs(passou - certo) > 1100 and not (alto_antes and cm >= 60):
                problemas.append(f"linha {numero}: passaram {passou / 1000:.0f} s, e o intervalo é {certo // 1000}")
        antes = (agora, cm)
    faltam = [v for v in ("rio calmo", "subida", "volta ao calmo", "sem medida") if v not in vistos]
    return problemas + [f"falta mostrar: {v}" for v in faltam]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_rio.py monitor.txt")
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        achados = conferir(arquivo)
    print("\n".join(achados) if achados else "OK: a comunidade fica sabendo, e a bateria agradece")
    sys.exit(1 if achados else 0)
