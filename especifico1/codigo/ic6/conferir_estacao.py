"""Confere o nome, a contagem e os segredos da estação 1.6. Uso: python conferir_estacao.py monitor.txt sketch.ino"""
import json
import re
import sys


def conferir(textos, codigo):
    """Devolve a lista de problemas."""
    problemas, esperada, leituras, partidas = [], 1, 0, 0
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
        except json.JSONDecodeError:
            problemas.append(f"linha {numero}: não é JSON")
            continue
        if "status" in linha:
            esperada, partidas = 1, partidas + 1
        elif "estado" in linha:
            leituras += 1
            if not linha.get("id"):
                problemas.append(f"linha {numero}: falta o id do aparelho")
            if linha.get("seq") != esperada:
                problemas.append(f"linha {numero}: esperava a mensagem {esperada}, e veio {linha.get('seq')}")
            esperada = linha.get("seq") + 1 if isinstance(linha.get("seq"), int) else esperada + 1
    if leituras < 5:
        problemas.append("mostre pelo menos 5 leituras")
    if not partidas:
        problemas.append("falta a linha de status, do começo")
    if re.search(r'\b(SENHA|REDE)\s*=\s*"', codigo):
        problemas.append("a rede e a senha estão no sketch.ino; passe para o segredos.h")
    if '#include "segredos.h"' not in codigo:
        problemas.append("o sketch.ino não usa o segredos.h")
    return problemas


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python conferir_estacao.py monitor.txt sketch.ino")
    with open(sys.argv[1], encoding="utf-8") as monitor, open(sys.argv[2], encoding="utf-8") as sketch:
        achados = conferir(monitor, sketch.read())
    print("\n".join(achados) if achados else "OK: tem nome, conta sem falhar e não conta segredo")
    sys.exit(1 if achados else 0)
