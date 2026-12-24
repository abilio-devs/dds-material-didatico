"""O painel da estação (capítulo BD11, Passo 4): do dado tratado a um resumo que se lê.

Rode: python painel.py                        o resumo das sessões e o gráfico da 2026-12-08-lab2
      python painel.py --sessao 2026-12-17-lab2
Grava também o painel_sessoes.csv (abre no DBeaver ou na planilha).
"""
import argparse
import csv
from pathlib import Path

from conectar import conectar

PASTA = Path(__file__).parent

RESUMO = """
SELECT s.codigo, s.local, s.inicio,
       count(*) AS leituras,
       round(avg(l.temp_c), 1) AS media,
       min(l.temp_c) AS minima,
       max(l.temp_c) AS maxima,
       round(avg(l.ventilador::int) * 100) AS pct_ventilador,
       count(*) FILTER (WHERE l.alerta) AS alertas
FROM sessao s
JOIN leitura l ON l.codigo_sessao = s.codigo
GROUP BY s.codigo, s.local, s.inicio
ORDER BY s.inicio
"""

# date_bin: o date_trunc de qualquer tamanho. Aqui, faixas de 5 minutos a partir do início.
FAIXAS = """
SELECT date_bin('5 minutes', l.data_hora, s.inicio) AS faixa,
       round(avg(l.temp_c), 1) AS media,
       count(*) FILTER (WHERE l.alerta) AS alertas
FROM leitura l
JOIN sessao s ON s.codigo = l.codigo_sessao
WHERE l.codigo_sessao = %s
GROUP BY faixa
ORDER BY faixa
"""


def barra(valor, minimo=22.0, maximo=31.0, largura=36):
    """Uma barra de texto proporcional ao valor (cada bloco vale 0,25 °C)."""
    blocos = round((float(valor) - minimo) / (maximo - minimo) * largura)
    return "█" * max(0, min(largura, blocos))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--sessao", default="2026-12-08-lab2")
    parser.add_argument("--csv", type=Path, default=PASTA / "painel_sessoes.csv")
    args = parser.parse_args(argv)

    with conectar() as conexao:
        conexao.execute("SET search_path TO estacao")
        cursor = conexao.execute(RESUMO)
        colunas = [c.name for c in cursor.description]
        sessoes = cursor.fetchall()
        faixas = conexao.execute(FAIXAS, (args.sessao,)).fetchall()

    print("Sessão           Local  Início  Leituras  Média  Mín   Máx   Vent.  Alertas")
    for codigo, local, inicio, n, media, minima, maxima, vent, alertas in sessoes:
        print(f"{codigo}  {local}  {inicio:%H:%M}  {n:>8}  {media:>5}  {minima:>4}  {maxima:>4}"
              f"  {vent:>4}%  {alertas:>7}")
    print(f"\nTemperatura média a cada 5 minutos · {args.sessao} (cada █ = 0,25 °C acima de 22 °C)")
    for faixa, media, alertas in faixas:
        aviso = f"  ⚠ {alertas} alerta(s)" if alertas else ""
        print(f"{faixa:%H:%M}  {media:>4}  {barra(media)}{aviso}")

    with open(args.csv, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(colunas)
        escritor.writerows(sessoes)
    print(f"\nResumo gravado em {args.csv.name}")


if __name__ == "__main__":
    main()
