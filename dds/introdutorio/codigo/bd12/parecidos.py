"""Chamados parecidos no help desk, pelo PostgreSQL com pgvector (capítulo BD12).

Rode: python parecidos.py --carregar               (põe os 80 vetores do CSV no banco)
      python parecidos.py 44                       (os 5 mais parecidos com o chamado 44)
      python parecidos.py --texto "Projetor da 105 desligando sozinho"
      python parecidos.py 77 --quantos 3

O vetor de um texto novo é feito aqui mesmo, em Python puro, pelo vetor_texto.py (o mesmo
método dos 80 chamados). A senha do banco fica no .env, como no BD7 (conectar.py).
"""
import argparse
import csv
from pathlib import Path

from vetor_texto import carregar_modelo, como_texto, vetor_do_texto

PASTA = Path(__file__).parent

CONSULTA_POR_NUMERO = """
    SELECT c.numero, c.descricao, c.status,
           round((v.embedding <=> alvo.embedding)::numeric, 3) AS distancia
    FROM chamado_vetor v
    JOIN chamado c ON c.numero = v.numero_chamado
    CROSS JOIN (SELECT embedding FROM chamado_vetor WHERE numero_chamado = %(numero)s) AS alvo
    WHERE v.numero_chamado <> %(numero)s
    ORDER BY v.embedding <=> alvo.embedding
    LIMIT %(quantos)s
"""

CONSULTA_POR_VETOR = """
    SELECT c.numero, c.descricao, c.status,
           round((v.embedding <=> %(vetor)s::vector)::numeric, 3) AS distancia
    FROM chamado_vetor v
    JOIN chamado c ON c.numero = v.numero_chamado
    ORDER BY v.embedding <=> %(vetor)s::vector
    LIMIT %(quantos)s
"""


def ler_csv(caminho):
    """As linhas do vetores_chamados.csv: [(numero_chamado, '[0.1,...]'), ...]."""
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return [(int(linha["numero_chamado"]), linha["embedding"])
                for linha in csv.DictReader(arquivo)]


def carregar(conexao, caminho):
    """Grava os vetores do CSV. Pode rodar de novo: o vetor que já existe é trocado."""
    linhas = ler_csv(caminho)
    with conexao.cursor() as cursor:
        cursor.executemany(
            "INSERT INTO chamado_vetor (numero_chamado, embedding) VALUES (%s, %s::vector) "
            "ON CONFLICT (numero_chamado) DO UPDATE SET embedding = EXCLUDED.embedding",
            linhas)
    conexao.commit()
    return len(linhas)


def parecidos_com_chamado(conexao, numero, quantos=5):
    existe = conexao.execute("SELECT 1 FROM chamado_vetor WHERE numero_chamado = %s",
                             (numero,)).fetchone()
    if existe is None:
        raise ValueError(f"o chamado {numero} não tem vetor (rode o --carregar?)")
    return conexao.execute(CONSULTA_POR_NUMERO, {"numero": numero, "quantos": quantos}).fetchall()


def parecidos_com_texto(conexao, texto, quantos=5, modelo=None):
    vetor, desconhecidas = vetor_do_texto(texto, modelo or carregar_modelo())
    if not any(vetor):
        raise ValueError("nenhuma palavra do texto existe no vocabulário dos 80 chamados")
    linhas = conexao.execute(CONSULTA_POR_VETOR,
                             {"vetor": como_texto(vetor), "quantos": quantos}).fetchall()
    return linhas, desconhecidas


def mostrar(linhas):
    for numero, descricao, status, distancia in linhas:
        print(f"  {numero:>3}  {distancia:.3f}  {descricao:<40} {status}")


def main(argumentos=None):
    from conectar import conectar

    parser = argparse.ArgumentParser(description="Chamados parecidos (pgvector)")
    parser.add_argument("numero", nargs="?", type=int, help="número do chamado")
    parser.add_argument("--texto", help="texto de um chamado novo")
    parser.add_argument("--quantos", type=int, default=5)
    parser.add_argument("--carregar", nargs="?", const=PASTA / "dados" / "vetores_chamados.csv",
                        type=Path, help="grava os vetores do CSV no banco")
    args = parser.parse_args(argumentos)
    with conectar() as conexao:
        if args.carregar:
            total = carregar(conexao, args.carregar)
            print(f"Gravei {total} vetores de {args.carregar.name}")
        if args.numero is not None:
            descricao = conexao.execute("SELECT descricao FROM chamado WHERE numero = %s",
                                        (args.numero,)).fetchone()
            print(f"Parecidos com o chamado {args.numero}: {descricao[0] if descricao else '?'}")
            mostrar(parecidos_com_chamado(conexao, args.numero, args.quantos))
        if args.texto:
            linhas, desconhecidas = parecidos_com_texto(conexao, args.texto, args.quantos)
            print(f"Parecidos com o texto: {args.texto!r}")
            if desconhecidas:
                print("  (palavras que o método não conhece:", ", ".join(desconhecidas) + ")")
            mostrar(linhas)


if __name__ == "__main__":
    try:
        main()
    except ValueError as erro:
        raise SystemExit(f"Não deu: {erro}") from None
