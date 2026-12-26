"""Confere o mensagens.txt do escutar.py. Uso: python conferir_mensagens.py estacao (ou moinho)"""
import json
import sys


def ler(textos):
    """Devolve (guardada?, fim do tópico, texto) de cada linha."""
    linhas = (texto.rstrip("\n").split("\t", 2) for texto in textos)
    return [(quando == "guardada", topico.split("/", 2)[-1], conteudo) for quando, topico, conteudo in linhas]


def objeto(texto):
    try:
        dados = json.loads(texto)
    except json.JSONDecodeError:
        return {}
    return dados if isinstance(dados, dict) else {}


def conferir_estado(linhas, topico):
    estados = [(guardada, texto) for guardada, t, texto in linhas if t == topico]
    problemas = []
    if (False, "online") not in estados:
        problemas.append("ninguém viu a chegada: abra o escutar.py ANTES de rodar o simulador")
    if (False, "offline") not in estados:
        problemas.append("falta a queda: pare o simulador e espere uns 25 segundos com o escutar.py aberto")
    if estados and not [e for e in estados if e[0]]:
        problemas.append("falta ver quem chega tarde: feche o escutar.py e abra de novo depois da queda")
    elif estados and [e for e in estados if e[0]][-1][1] != "offline":
        problemas.append("quem chega tarde acha que ela ainda está no ar")
    return problemas


def conferir_estacao(linhas):
    problemas = conferir_estado(linhas, "lab2/estado")
    leituras = [objeto(texto) for _, topico, texto in linhas if topico == "lab2/leitura"]
    if len(leituras) < 5:
        problemas.append(f"chegaram {len(leituras)} leituras; preciso de 5. Elas cabem no pacote?")
    for leitura in leituras:
        faltam = [chave for chave in ("id", "partida", "seq", "temp_c", "estado") if chave not in leitura]
        if faltam:
            problemas.append(f"uma leitura veio sem {', '.join(faltam)}")
            break
    eventos = [objeto(texto) for _, topico, texto in linhas if topico == "lab2/evento"]
    if not any(e.get("evento") == "silenciado" and e.get("por") == "comando" for e in eventos):
        problemas.append("mande silenciar em lab2/comando, e a estação deve contar que obedeceu")
    if not any(e.get("evento") == "comando_recusado" for e in eventos):
        problemas.append("mande uma ordem que não existe, e a estação deve contar que recusou")
    return problemas


def conferir_moinho(linhas):
    problemas = conferir_estado(linhas, "moinho/estado")
    if len([1 for _, topico, _ in linhas if topico == "moinho/vento"]) < 3:
        problemas.append("o painel, que ouve moinho/vento, recebeu menos de 3 medidas")
    if not any(topico == "moinho/laudo" and objeto(texto).get("aprovado") for _, topico, texto in linhas):
        problemas.append("o laudo não chegou")
    if (False, "moinho/evento", "freio solto") not in linhas:
        problemas.append("mandaram soltar em moinho/freio, e o freio não soltou")
    vezes = linhas.count((False, "moinho/estado", "online"))
    if vezes > 1:
        problemas.append(f"o moinho entrou {vezes} vezes: por que ele caiu?")
    return problemas


if __name__ == "__main__":
    casos = {"estacao": conferir_estacao, "moinho": conferir_moinho}
    if len(sys.argv) != 2 or sys.argv[1] not in casos:
        sys.exit("Uso: python conferir_mensagens.py estacao (ou moinho)")
    with open("mensagens.txt", encoding="utf-8") as arquivo:
        achados = casos[sys.argv[1]](ler(arquivo))
    print("\n".join(achados) if achados else "OK: chega, obedece, avisa quando some e não engana quem chega tarde")
    sys.exit(1 if achados else 0)
