"""Confere a cópia do monitor serial da estação. Uso: python conferir_monitor.py monitor.txt"""
import json
import sys

CHAVES = {"sala", "t_s", "temp_c", "umid_pct", "luz_pct", "ventilador", "alerta"}


def ler(caminho):
    """Devolve as linhas em JSON, com o número de cada uma, e os problemas de formato."""
    linhas, problemas = [], []
    with open(caminho, encoding="utf-8") as arquivo:
        for numero, texto in enumerate(arquivo, 1):
            texto = texto.strip()
            if not texto.startswith("{"):
                continue  # mensagens da própria placa
            try:
                linhas.append((numero, json.loads(texto)))
            except json.JSONDecodeError:
                problemas.append(f"linha {numero}: não é JSON")
    return linhas, problemas


def conferir(linhas):
    """Refaz a conta de cada leitura e devolve (problemas, situações que faltou mostrar)."""
    problemas, vistas = [], set()
    ligado, tempo = False, None
    for numero, linha in linhas:
        if "status" in linha:
            ligado, tempo = False, None
            continue
        if "erro" in linha:
            vistas.add("o sensor desligado")
            tempo = None
            continue
        faltam = sorted(CHAVES - linha.keys())
        if faltam:
            problemas.append(f"linha {numero}: falta {', '.join(faltam)}")
            continue
        temp = linha["temp_c"]
        if tempo is not None and not 4 <= linha["t_s"] - tempo <= 7:
            problemas.append(f"linha {numero}: passaram {linha['t_s'] - tempo} s desde a leitura anterior")
        tempo = linha["t_s"]
        if temp >= 28:
            ligado = True
            vistas.add("28 °C ou mais")
        elif temp <= 26:
            ligado = False
        else:
            vistas.add("entre 26 e 28 °C, ligado" if ligado else "entre 26 e 28 °C, desligado")
        if linha["ventilador"] != int(ligado):
            problemas.append(f"linha {numero}: a {temp} °C, o ventilador devia estar {int(ligado)}")
        if linha["alerta"] != int(temp >= 28 or linha["umid_pct"] > 70):
            problemas.append(f"linha {numero}: alerta errado")
        if linha["umid_pct"] > 70:
            vistas.add("umidade acima de 70%")
        if linha["luz_pct"] < 20:
            vistas.add("luz abaixo de 20%")
        if linha["luz_pct"] > 80:
            vistas.add("luz acima de 80%")
    todas = ["28 °C ou mais", "entre 26 e 28 °C, ligado", "entre 26 e 28 °C, desligado",
             "umidade acima de 70%", "luz abaixo de 20%", "luz acima de 80%", "o sensor desligado"]
    return problemas, [s for s in todas if s not in vistas]


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_monitor.py monitor.txt")
    linhas, problemas = ler(sys.argv[1])
    mais, faltam = conferir(linhas)
    for problema in problemas + mais:
        print("ERRO  ", problema)
    for situacao in faltam:
        print("FALTA MOSTRAR  ", situacao)
    if problemas or mais or faltam:
        sys.exit(1)
    print(f"OK: {len(linhas)} linhas, e todas as situações aparecem")


if __name__ == "__main__":
    main()
