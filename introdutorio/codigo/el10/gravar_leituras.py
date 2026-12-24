"""Capítulo EL10: grava em leituras.csv as linhas JSON que a estação mandou."""
import csv
import json
from pathlib import Path

CAMPOS = ["sessao", "t_s", "temp_c", "umid_pct", "luz_pct", "ventilador", "alerta"]
FAIXAS = {"temp_c": (-40, 80), "umid_pct": (0, 100), "luz_pct": (0, 100)}


def ler_linha(texto):
    """Devolve o dicionário da leitura, ou None se a linha não é uma leitura."""
    texto = texto.strip()
    if not texto.startswith("{"):
        return None
    try:
        dado = json.loads(texto)
    except json.JSONDecodeError:
        return None
    if "temp_c" not in dado:  # status, erro do sensor etc.
        return None
    return dado


def problemas(leitura):
    """Devolve a lista de problemas da leitura (vazia se está tudo certo)."""
    erros = []
    for campo, (minimo, maximo) in FAIXAS.items():
        valor = leitura.get(campo)
        if valor is None:
            erros.append(f"falta {campo}")
        elif not minimo <= valor <= maximo:
            erros.append(f"{campo} fora da faixa: {valor}")
    return erros


def gravar(leituras, sessao, caminho):
    """Acrescenta as leituras ao CSV; escreve o cabeçalho se o arquivo é novo."""
    caminho = Path(caminho)
    novo = not caminho.exists()
    with open(caminho, "a", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        if novo:
            escritor.writeheader()
        for leitura in leituras:
            linha = {campo: leitura.get(campo) for campo in CAMPOS}
            linha["sessao"] = sessao
            escritor.writerow(linha)


def processar(linhas, sessao, caminho):
    """Lê, confere e grava. Devolve (gravadas, ignoradas, rejeitadas)."""
    boas = []
    ignoradas = 0
    rejeitadas = 0
    for texto in linhas:
        leitura = ler_linha(texto)
        if leitura is None:
            ignoradas = ignoradas + 1
        elif problemas(leitura):
            rejeitadas = rejeitadas + 1
            print("Rejeitada:", ", ".join(problemas(leitura)))
        else:
            boas.append(leitura)
    gravar(boas, sessao, caminho)
    return len(boas), ignoradas, rejeitadas


if __name__ == "__main__":
    origem = input("Arquivo copiado do Monitor Serial: ").strip()
    sessao = input("Nome da sessão (ex.: 2027-10-05-lab2): ").strip()
    with open(origem, encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()
    gravadas, ignoradas, rejeitadas = processar(linhas, sessao, "leituras.csv")
    print(f"Gravadas: {gravadas} | ignoradas: {ignoradas} | rejeitadas: {rejeitadas}")
