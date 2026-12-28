"""Capítulo EL9: transforma as linhas JSON da estação em CSV."""
import csv
import json

CAMPOS = ["n", "temp_c", "umid_pct", "luz_pct"]


def linha_para_leitura(linha):
    """Devolve a leitura como dicionário, ou None se a linha não servir.

    Ignora mensagens como "Conectando...", linhas cortadas e leituras
    que chegaram sem algum dos campos.
    """
    linha = linha.strip()
    if not linha.startswith("{"):
        return None
    try:
        dados = json.loads(linha)
    except json.JSONDecodeError:
        return None
    for campo in CAMPOS:
        if campo not in dados:
            return None
    return {campo: dados[campo] for campo in CAMPOS}


def ler_serial(caminho):
    """Lê o texto copiado do Monitor Serial e devolve a lista de leituras."""
    leituras = []
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            leitura = linha_para_leitura(linha)
            if leitura is not None:
                leituras.append(leitura)
    return leituras


def gravar_csv(leituras, caminho):
    """Grava as leituras num CSV com cabeçalho."""
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(leituras)


if __name__ == "__main__":
    leituras = ler_serial("serial.txt")
    gravar_csv(leituras, "leituras.csv")
    print(f"{len(leituras)} leituras gravadas em leituras.csv")
