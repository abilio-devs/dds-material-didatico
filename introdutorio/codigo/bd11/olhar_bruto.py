"""Capítulo BD11, Passo 1: olhar o dado bruto antes de mexer nele.

Rode: python olhar_bruto.py   (ou: python olhar_bruto.py outro_arquivo.csv)
Conta as linhas e as sessões do leituras.csv, mostra o tamanho do arquivo e faz a conta
de quanto dado a estação gera em um ano, sozinha e com 50 estações.
"""
import csv
import sys
from pathlib import Path

PASTA = Path(__file__).parent
POR_DIA = 24 * 60 * 60 // 5  # uma leitura a cada 5 s


def resumo(caminho):
    """Devolve {sessao: (leituras, maior t_s)} e o tamanho médio de uma linha, em bytes."""
    sessoes = {}
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            n, maior = sessoes.get(linha["sessao"], (0, 0))
            sessoes[linha["sessao"]] = (n + 1, max(maior, int(linha["t_s"])))
    total = sum(n for n, _ in sessoes.values())
    bytes_por_linha = Path(caminho).stat().st_size / total
    return sessoes, bytes_por_linha


def humano(numero_bytes):
    for unidade in ("B", "KB", "MB", "GB", "TB"):
        if numero_bytes < 1000:
            return f"{numero_bytes:.1f} {unidade}".replace(".", ",")
        numero_bytes /= 1000
    return f"{numero_bytes:.1f} PB".replace(".", ",")


if __name__ == "__main__":
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else PASTA / "dados" / "leituras.csv"
    sessoes, por_linha = resumo(caminho)
    total = sum(n for n, _ in sessoes.values())
    print(f"{caminho.name}: {total} leituras em {len(sessoes)} sessões, "
          f"{humano(caminho.stat().st_size)} (cerca de {por_linha:.0f} bytes por linha)")
    for sessao, (n, maior) in sessoes.items():
        esperadas = maior // 5 + 1
        print(f"  {sessao}: {n} leituras, t_s de 0 a {maior} ({esperadas - n} faltando)")
    for estacoes, texto in ((1, " 1 estação ligada"), (50, "50 estações ligadas")):
        linhas = POR_DIA * 365 * estacoes
        milhar = f"{linhas:,}".replace(",", ".")
        print(f"{texto} o ano inteiro: {milhar} linhas, {humano(linhas * por_linha)} de CSV")
