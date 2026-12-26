"""Confere o ensaio das quebras. Uso: python conferir_ensaio.py estacao (ou neblina)

estacao: precisa do monitor.txt (copiado do simulador) e do mensagens.txt (do escutar.py), do mesmo ensaio.
neblina: precisa só do monitor.txt.
"""
import json
import re
import sys


def objetos(textos):
    achados = []
    for texto in textos:
        try:
            dados = json.loads(texto)
        except json.JSONDecodeError:
            continue
        if isinstance(dados, dict):
            achados.append(dados)
    return achados


def conferir_monitor(linhas):
    problemas = []
    ligou = [m for m in linhas if m.get("evento") == "ligou"]
    if not any(m.get("motivo") == "travou" for m in ligou):
        problemas.append("falta a trava: digite t no monitor e espere 5 segundos. Ela deve ligar de novo e dizer que travou")
    vezes = [m.get("vezes", 0) for m in ligou]
    if any(b <= a for a, b in zip(vezes, vezes[1:])):
        problemas.append("a contagem de vezes que ligou voltou atrás: ela está na memória permanente?")
    if not any(m.get("evento") == "rede" and not m.get("ligada") for m in linhas):
        problemas.append("falta a queda da rede: digite r, espere meio minuto e digite r de novo")
    return problemas


def quedas(linhas):
    """Os trechos sem rede: (partida, de, até), em segundos desde que ligou."""
    achadas, partida, caiu = [], None, None
    for m in linhas:
        if m.get("evento") == "ligou":
            partida, caiu = m.get("partida"), None
        elif m.get("evento") == "rede" and not m["ligada"]:
            caiu = m["t_ms"] / 1000
        elif m.get("evento") == "rede" and caiu is not None:
            achadas.append((partida, caiu, m["t_ms"] / 1000))
            caiu = None
    return achadas


def conferir_chegada(linhas, leituras):
    problemas = []
    longas = [q for q in quedas(linhas) if q[2] - q[1] >= 20]
    if not longas:
        return ["deixe a rede fora por pelo menos 20 segundos e traga de volta"]
    for partida, caiu, voltou in longas:
        no_meio = [r for r in linhas if "seq" in r and r.get("partida") == partida and caiu < r["t_s"] < voltou]
        chegaram = {(r.get("partida"), r["seq"]) for r in leituras}
        perdidas = [r["seq"] for r in no_meio if (partida, r["seq"]) not in chegaram]
        if perdidas:
            problemas.append(f"medidas sem rede que não chegaram depois: {len(perdidas)} (seq {', '.join(map(str, perdidas[:5]))}…)")
    if not any(isinstance(r.get("medido_em"), int) for r in leituras):
        problemas.append("nenhuma leitura diz quando foi medida (medido_em)")
    for a, b in zip(leituras, leituras[1:]):
        if a.get("partida") == b.get("partida") and isinstance(a.get("medido_em"), int) and isinstance(b.get("medido_em"), int) and b["medido_em"] <= a["medido_em"]:
            problemas.append(f"as leituras {a['seq']} e {b['seq']} dizem a mesma hora: é a do envio, e não a da medida")
            break
    qualidades = {r.get("qualidade") for r in leituras}
    if not {"boa", "suspeita"} <= qualidades:
        problemas.append("preciso ver leitura boa e suspeita: deixe o sensor parado por um minuto e depois mexa nele")
    return problemas


def conferir_neblina(textos):
    problemas = []
    agora, sem_rede, voltou, medidas, falsas, enviadas, gravacoes = 0, None, False, [], 0, [], []
    for texto in textos:
        if texto.startswith("rede desligada"):
            sem_rede = agora
        elif texto.startswith("rede ligada") and sem_rede is not None:
            voltou, sem_rede = True, None
        elif m := re.match(r"medida (\d+) s: (-?\d+) m, (boa|sem medida), (\d+)", texto):
            agora = int(m[1])
            medidas.append(agora)
            falsas += m[3] == "sem medida"
            gravacoes.append(int(m[4]))
        elif m := re.match(r'enviada \{"t_s":(\d+)', texto):
            enviadas.append(int(m[1]))
    if sem_rede is not None and medidas[-1:] == [sem_rede]:
        problemas.append("sem rede, ela parou de medir e nem respondeu ao teclado: ficou presa esperando")
    elif not voltou:
        problemas.append("tire a rede com r, espere meio minuto e devolva com r")
    if any(b - a > 7 for a, b in zip(medidas, medidas[1:]) if b > a):
        problemas.append("houve um buraco nas medidas: ela parou de medir para esperar alguma coisa")
    if sum(t.startswith("ligou") for t in textos) < 2:
        problemas.append("prenda a lente (chave para GND) por 10 segundos: ela deveria reiniciar, e não reiniciou")
    if not falsas:
        problemas.append("leve a luz até o fim da escala: ela deveria dizer sem medida, e inventou um número")
    if len(enviadas) != len(set(enviadas)) and any(a == b for a, b in zip(enviadas, enviadas[1:])):
        problemas.append("várias medidas foram enviadas com a mesma hora: é a hora do envio")
    if len(set(gravacoes)) > 3:
        problemas.append(f"gravou {gravacoes[-1]} vezes na memória permanente neste ensaio: ela se gasta")
    return problemas


def ler(nome):
    with open(nome, encoding="utf-8") as arquivo:
        return [linha.rstrip("\n") for linha in arquivo]


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("estacao", "neblina"):
        sys.exit("Uso: python conferir_ensaio.py estacao (ou neblina)")
    if sys.argv[1] == "neblina":
        achados = conferir_neblina(ler("monitor.txt"))
    else:
        no_monitor = objetos(ler("monitor.txt"))
        chegaram = [d for d in objetos(linha.split("\t", 2)[-1] for linha in ler("mensagens.txt")) if "seq" in d]
        achados = conferir_monitor(no_monitor) + conferir_chegada(no_monitor, chegaram)
    print("\n".join(achados) if achados else "OK: quebrou, avisou, voltou sozinha e não perdeu nem inventou")
    sys.exit(1 if achados else 0)
