"""Confere o monitor da estação 1.2. Uso: python conferir_estacao.py monitor.txt"""
import json
import sys

VENTILADOR, ALERTA, SILENCIADO, ESCURO = 1, 2, 4, 8
CHAVES = {"sala", "t_s", "temp_c", "umid_pct", "luz_pct", "estado", "voltas"}
SILENCIO = 20  # segundos
SITUACOES = ["ventilador ligado", "alerta sem silêncio", "alerta silenciado", "alerta de volta depois do silêncio",
             "sala escura", "sensor desligado"]


def conferir(textos):
    """Refaz o byte de estado de cada leitura. Devolve (problemas, situações vistas)."""
    problemas, vistas = [], set()
    ligado, tempo, silencio, calou = False, None, None, False
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
        except json.JSONDecodeError:
            problemas.append(f"linha {numero}: não é JSON")
            continue
        if "status" in linha:
            ligado, tempo, silencio, calou = False, None, None, False
            continue
        if linha.get("evento") == "silenciado":
            silencio = linha["t_s"]
            continue
        if "erro" in linha:
            vistas.add("sensor desligado")
            tempo = None
            continue
        if CHAVES - linha.keys():
            problemas.append(f"linha {numero}: falta {', '.join(sorted(CHAVES - linha.keys()))}")
            continue
        t, temp, estado = linha["t_s"], linha["temp_c"], linha["estado"]
        if tempo is not None and not 4 <= t - tempo <= 6:
            problemas.append(f"linha {numero}: passaram {t - tempo} s desde a leitura anterior")
        tempo = t
        ligado = temp >= 28 or (ligado and temp > 26)
        alerta = temp >= 28 or linha["umid_pct"] > 70
        calado = silencio is not None and t - silencio < SILENCIO
        certo = ligado * VENTILADOR + alerta * ALERTA + calado * SILENCIADO + (linha["luz_pct"] < 20) * ESCURO
        na_virada = silencio is not None and abs(t - silencio - SILENCIO) <= 1  # o arredondamento não deixa saber
        if na_virada:
            certo = (certo & ~SILENCIADO) | (estado & SILENCIADO)
        if estado != certo:
            problemas.append(f"linha {numero}: estado {estado:04b}, esperava {certo:04b}")
        if linha["voltas"] < 1000:
            problemas.append(f"linha {numero}: só {linha['voltas']} voltas em 5 s; algum delay está segurando o loop")
        if certo & VENTILADOR:
            vistas.add("ventilador ligado")
        if certo & ESCURO:
            vistas.add("sala escura")
        if certo & ALERTA:
            if certo & SILENCIADO:
                calou = True
                vistas.add("alerta silenciado")
            else:
                vistas.add("alerta de volta depois do silêncio" if calou else "alerta sem silêncio")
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
    print("OK: o byte de estado está certo, e nada segura o loop")
