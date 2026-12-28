"""Capítulo EL7, Passo 6: confere as contas do ESP32 a partir do CSV."""
import csv

from conversao import bruto_para_volts, luz_pct, ntc_celsius

ESCURO = 150  # a mesma calibração do estacao_ad.ino
CLARO = 3900
TOLERANCIA = {"volts_luz": 0.001, "luz_pct": 0.1, "temp_c": 0.1}


def conferir_linha(linha):
    """Recalcula uma linha do CSV e devolve a lista das colunas erradas."""
    bruto_luz = int(linha["bruto_luz"])
    bruto_temp = int(linha["bruto_temp"])
    esperado = {
        "volts_luz": bruto_para_volts(bruto_luz),
        "luz_pct": luz_pct(bruto_luz, ESCURO, CLARO),
        "temp_c": ntc_celsius(bruto_temp),
    }
    erradas = []
    for coluna, valor in esperado.items():
        if valor is None or abs(valor - float(linha[coluna])) > TOLERANCIA[coluna]:
            erradas.append(coluna)
    return erradas


def conferir_arquivo(caminho):
    """Confere todas as linhas, mostra as erradas e devolve quantos erros achou."""
    erros = 0
    with open(caminho, encoding="utf-8") as arquivo:
        for numero, linha in enumerate(csv.DictReader(arquivo), start=1):
            erradas = conferir_linha(linha)
            if erradas:
                print(f"Linha {numero}: confira {', '.join(erradas)}")
            erros = erros + len(erradas)
    return erros


if __name__ == "__main__":
    nome = input("Arquivo CSV: ").strip()
    total = conferir_arquivo(nome)
    print(f"Erros encontrados: {total}")
