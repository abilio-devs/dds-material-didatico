"""Confere o monitor da estação 1.3. Uso: python conferir_estacao.py monitor.txt"""
import json
import sys

VENTILADOR, ALERTA, SILENCIADO, ESCURO, OCUPADA, PORTA = 1, 2, 4, 8, 16, 32
CHAVES = {"sala", "t_s", "temp_bruta", "temp_c", "umid_pct", "luz_pct", "porta_cm", "estado", "voltas"}
CAL_A, CAL_B = 0.95, -0.2  # os números da sua ficha de calibração
SILENCIO = 20  # segundos
VAZIA, FOLGA = 30, 12  # segundos; a folga é o tempo que o sensor segura o sinal
SITUACOES = ["ventilador ligado", "alerta sem silêncio", "sala escura", "sala ocupada", "sala vazia de novo",
             "porta aberta", "porta fechada", "porta sem medida"]


def conferir(textos):
    """Refaz o byte de estado de cada leitura. Devolve (problemas, situações vistas)."""
    problemas, vistas = [], set()
    ligado, tempo, silencio, calou, movimento = False, None, None, False, None
    for numero, texto in enumerate(textos, 1):
        if not texto.strip().startswith("{"):
            continue
        try:
            linha = json.loads(texto)
        except json.JSONDecodeError:
            problemas.append(f"linha {numero}: não é JSON")
            continue
        if "status" in linha:
            ligado, tempo, silencio, calou, movimento = False, None, None, False, None
            continue
        if linha.get("evento") == "silenciado":
            silencio = linha["t_s"]
            continue
        if linha.get("evento") == "movimento":
            movimento = linha["t_s"]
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
        if abs(CAL_A * linha["temp_bruta"] + CAL_B - temp) > 0.11:
            problemas.append(f"linha {numero}: {linha['temp_bruta']} calibrado não dá {temp}")
        ligado = temp >= 28 or (ligado and temp > 26)
        alerta = temp >= 28 or linha["umid_pct"] > 70
        calado = silencio is not None and t - silencio < SILENCIO
        certo = ligado * VENTILADOR + alerta * ALERTA + calado * SILENCIADO + (linha["luz_pct"] < 20) * ESCURO
        porta = linha["porta_cm"]
        certo += (porta is not None and porta > 100) * PORTA
        na_virada = silencio is not None and abs(t - silencio - SILENCIO) <= 1  # o arredondamento não deixa saber
        if na_virada:
            certo = (certo & ~SILENCIADO) | (estado & SILENCIADO)
        parada = None if movimento is None else t - movimento
        if parada is not None and VAZIA <= parada <= VAZIA + FOLGA:
            certo |= estado & OCUPADA  # pode ter havido movimento contínuo
        elif parada is not None and parada < VAZIA:
            certo |= OCUPADA
        if estado != certo:
            problemas.append(f"linha {numero}: estado {estado:06b}, esperava {certo:06b}")
        if linha["voltas"] < 1000:
            problemas.append(f"linha {numero}: só {linha['voltas']} voltas em 5 s; algum delay está segurando o loop")
        vistas.add("porta sem medida" if porta is None else "porta aberta" if porta > 100 else "porta fechada")
        if certo & OCUPADA:
            vistas.add("sala ocupada")
        elif movimento is not None:
            vistas.add("sala vazia de novo")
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
    print("OK: o byte de estado está certo, a calibração confere, e nada segura o loop")
