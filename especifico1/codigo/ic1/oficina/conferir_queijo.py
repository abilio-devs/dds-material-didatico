"""Confere o monitor da cura dos queijos. Uso: python conferir_queijo.py monitor.txt"""
import json
import sys


def conferir(textos):
    """Refaz o estado de cada leitura e devolve a lista de problemas."""
    problemas, vistos, seguidas = [], set(), 0
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
        except json.JSONDecodeError:
            problemas.append(f"linha {numero}: não é JSON")
            continue
        if "erro" in linha:
            # Só vale como prova se a falha chegou no meio de uma contagem
            vistos.add("falha no meio da contagem" if seguidas else "falha")
            continue
        if not {"t_s", "temp_c", "umid_pct", "estado"} <= linha.keys():
            problemas.append(f"linha {numero}: falta uma chave")
            continue
        boa = 10 <= linha["temp_c"] <= 14 and 80 <= linha["umid_pct"] <= 90
        seguidas = 0 if boa else seguidas + 1
        certo = "bom" if boa else "atencao" if seguidas < 3 else "perigo"
        vistos.add(certo)
        if linha["estado"] != certo:
            problemas.append(f"linha {numero}: esperava {certo}, veio {linha['estado']}")
    for situacao in ("bom", "atencao", "perigo", "falha no meio da contagem"):
        if situacao not in vistos:
            problemas.append(f"falta mostrar: {situacao}")
    return problemas


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_queijo.py monitor.txt")
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        achados = conferir(arquivo)
    print("\n".join(achados) if achados else "OK: os três estados e a falha estão certos")
    sys.exit(1 if achados else 0)
