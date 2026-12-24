"""Compara o PostgreSQL e o MongoDB nas mesmas perguntas (capítulo BD11, Passo 6).

Rode: python comparar.py                       as leituras do livro (esquema estacao)
      python comparar.py --esquema estacao_grande --banco-mongo helpdesk_ana_grande \
                         --de "2026-11-15 13:00"     o mês do gerar_leituras.py --grande

Para cada pergunta, roda cada versão 7 vezes e mostra a MEDIANA do tempo (a do meio,
que não se deixa levar por uma vez lenta), e confere que as respostas são iguais.
"""
import argparse
import statistics
import time
from datetime import datetime, timedelta
from decimal import Decimal

from conectar import conectar
from conectar_mongo import conectar_mongo

SQL = {
    "media_por_hora": """
        SELECT date_trunc('hour', data_hora) AS hora, count(*), avg(temp_c)
        FROM leitura GROUP BY hora ORDER BY hora""",
    "alertas_por_sessao": """
        SELECT codigo_sessao, count(*) FROM leitura WHERE alerta
        GROUP BY codigo_sessao ORDER BY codigo_sessao""",
    "uma_hora_por_minuto": """
        SELECT date_trunc('minute', data_hora) AS minuto, avg(temp_c)
        FROM leitura WHERE data_hora >= %(de)s AND data_hora < %(ate)s
        GROUP BY minuto ORDER BY minuto""",
}

HORA = {"$dateTrunc": {"date": "$data_hora", "unit": "hour"}}
MONGO = {
    "media_por_hora": {
        "leituras": [{"$group": {"_id": HORA, "n": {"$sum": 1}, "media": {"$avg": "$temp_c"}}},
                     {"$sort": {"_id": 1}}],
        "leituras_minuto": [
            {"$group": {"_id": {"$dateTrunc": {"date": "$minuto", "unit": "hour"}},
                        "n": {"$sum": "$n"}, "soma": {"$sum": "$temp_soma"}}},
            {"$set": {"media": {"$divide": ["$soma", "$n"]}}}, {"$sort": {"_id": 1}}],
        "leituras_ts": [{"$group": {"_id": HORA, "n": {"$sum": 1}, "media": {"$avg": "$temp_c"}}},
                        {"$sort": {"_id": 1}}],
    },
    "alertas_por_sessao": {
        "leituras": [{"$match": {"alerta": True}},
                     {"$group": {"_id": "$codigo_sessao", "n": {"$sum": 1}}}, {"$sort": {"_id": 1}}],
        "leituras_minuto": [{"$match": {"alertas": {"$gt": 0}}},
                            {"$group": {"_id": "$codigo_sessao", "n": {"$sum": "$alertas"}}},
                            {"$sort": {"_id": 1}}],
        "leituras_ts": [{"$match": {"alerta": True}},
                        {"$group": {"_id": "$sessao.codigo", "n": {"$sum": 1}}}, {"$sort": {"_id": 1}}],
    },
}


def janela_mongo(de, ate):
    """A pergunta da janela de 1 hora, nas três coleções (o filtro muda de campo)."""
    minuto = {"$dateTrunc": {"date": "$data_hora", "unit": "minute"}}
    por_leitura = [{"$match": {"data_hora": {"$gte": de, "$lt": ate}}},
                   {"$group": {"_id": minuto, "media": {"$avg": "$temp_c"}}}, {"$sort": {"_id": 1}}]
    return {"leituras": por_leitura,
            "leituras_minuto": [{"$match": {"minuto": {"$gte": de, "$lt": ate}}},
                                {"$group": {"_id": "$minuto", "n": {"$sum": "$n"},
                                            "soma": {"$sum": "$temp_soma"}}},
                                {"$set": {"media": {"$divide": ["$soma", "$n"]}}},
                                {"$sort": {"_id": 1}}],
            "leituras_ts": por_leitura}


def medir(funcao, vezes=7):
    """Roda a função várias vezes. Devolve (mediana em ms, a última resposta)."""
    tempos = []
    for _ in range(vezes):
        inicio = time.perf_counter()
        resposta = funcao()
        tempos.append((time.perf_counter() - inicio) * 1000)
    return statistics.median(tempos), resposta


def normalizar(linhas):
    """Deixa as respostas dos dois bancos comparáveis: (chave, número como float)."""
    return [(linha[0], float(linha[-1]) if isinstance(linha[-1], Decimal) else linha[-1])
            for linha in linhas]


def iguais(a, b):
    """Mesmas chaves e números iguais até a 3ª casa: o Postgres faz a conta da média com
    NUMERIC (exato) e o MongoDB com double (binário); a diferença fica lá na 15ª casa."""
    return len(a) == len(b) and all(
        x[0] == y[0] and abs(x[1] - y[1]) < 0.001 for x, y in zip(a, b))


def tamanhos(conexao, banco, colecoes):
    """Quanto ocupa cada versão: dados e índices, em MB (o MongoDB guarda comprimido)."""
    tabela, indices = conexao.execute(
        "SELECT pg_table_size('leitura'), pg_indexes_size('leitura')").fetchone()
    print("Tamanho em disco (MB)        dados   índices  documentos/linhas")
    total = conexao.execute("SELECT count(*) FROM leitura").fetchone()[0]
    print(f"  PostgreSQL  leitura        {tabela / 2**20:7.1f}  {indices / 2**20:7.1f}  {total:>9}")
    for nome in colecoes:
        stats = next(banco[nome].aggregate([{"$collStats": {"storageStats": {}}}]))["storageStats"]
        quantos = stats.get("timeseries", {}).get("bucketCount") or stats.get("count")
        print(f"  MongoDB     {nome:15}{stats['storageSize'] / 2**20:7.1f}  "
              f"{stats['totalIndexSize'] / 2**20:7.1f}  {quantos:>9}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--esquema", default="estacao")
    parser.add_argument("--banco-mongo", help="outro banco do MongoDB (padrão: o do .env)")
    parser.add_argument("--de", default="2026-12-08 13:00", help="início da janela de 1 hora")
    args = parser.parse_args(argv)

    de = datetime.fromisoformat(args.de)
    ate = de + timedelta(hours=1)
    cliente, banco = conectar_mongo()
    if args.banco_mongo:
        banco = cliente[args.banco_mongo]
    colecoes = [c for c in ("leituras", "leituras_minuto", "leituras_ts")
                if c in banco.list_collection_names()]
    with conectar() as conexao, cliente:
        conexao.execute(f"SET search_path TO {args.esquema}")
        total = conexao.execute("SELECT count(*) FROM leitura").fetchone()[0]
        print(f"{total} leituras · tempo mediano de 7 execuções, em milissegundos\n")
        for pergunta, consulta in SQL.items():
            ms, resposta_pg = medir(lambda c=consulta: conexao.execute(
                c, {"de": de, "ate": ate}).fetchall())
            esperado = normalizar(resposta_pg)
            print(f"{pergunta} ({len(resposta_pg)} linhas)")
            print(f"  PostgreSQL  leitura          {ms:8.1f} ms")
            pipelines = janela_mongo(de, ate) if pergunta == "uma_hora_por_minuto" else MONGO[pergunta]
            for nome in colecoes:
                ms, resposta = medir(lambda n=nome, p=pipelines[nome]: list(banco[n].aggregate(p)))
                # a média, quando a pergunta tem média; senão, a contagem
                linhas = [(d["_id"], d.get("media", d.get("n"))) for d in resposta]
                igual = "igual" if iguais(normalizar(linhas), esperado) else "DIFERENTE"
                print(f"  MongoDB     {nome:16} {ms:8.1f} ms  ({igual})")
            print()
        tamanhos(conexao, banco, colecoes)


if __name__ == "__main__":
    main()
