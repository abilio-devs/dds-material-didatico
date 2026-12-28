"""ETL das leituras da estação (capítulo BD11): extrai, transforma e carrega.

Rode (na pasta do capítulo, com o .env do BD10):
  python etl_leituras.py --testar                       só extrai e transforma (não grava)
  python etl_leituras.py --testar --csv dados/leituras_com_erro.csv
  python etl_leituras.py --destino postgres             carrega no PostgreSQL (esquema estacao)
  python etl_leituras.py --destino mongo                carrega no MongoDB
  python etl_leituras.py --json dados/monitor_2026-12-18-lab2.txt --sessao 2026-12-18-lab2
                                                        uma sessão que veio da serial, nos dois

O início de cada sessão vem do dados/sessoes.csv (sessao,inicio,local). A coluna nova
data_hora é o início da sessão mais t_s segundos.
"""
import argparse
import csv
import json
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

from psycopg import sql

PASTA = Path(__file__).parent
CAMPOS = ["sessao", "t_s", "temp_c", "umid_pct", "luz_pct", "ventilador", "alerta"]
FAIXAS = {"temp_c": (-40, 80), "umid_pct": (0, 100), "luz_pct": (0, 100)}
COLUNAS_PG = ["codigo_sessao", "t_s", "data_hora", "temp_c", "umid_pct", "luz_pct",
              "ventilador", "alerta"]


# ---------- E: extrair ----------

def ler_sessoes(caminho):
    """Devolve {codigo: {"inicio": datetime, "local": texto}} do sessoes.csv."""
    sessoes = {}
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            inicio = datetime.strptime(linha["inicio"], "%Y-%m-%d %H:%M:%S")
            sessoes[linha["sessao"]] = {"inicio": inicio, "local": linha["local"]}
    return sessoes


def extrair_csv(caminho):
    """Lê o leituras.csv do EL10. Devolve a lista de linhas, ainda como texto."""
    brutas = []
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        for numero, linha in enumerate(csv.DictReader(arquivo), start=2):
            linha["linha"] = numero  # a linha do arquivo, para a mensagem de erro
            brutas.append(linha)
    return brutas


def extrair_json(caminho, sessao):
    """Lê o texto da serial (uma linha JSON por leitura), como o EL10.

    Devolve (brutas, ignoradas): mensagens que não são leitura ("pronta", erro do DHT22,
    linha cortada, "Conectando ao Wi-Fi...") são ignoradas e só contadas.
    """
    brutas, ignoradas = [], 0
    with open(caminho, encoding="utf-8") as arquivo:
        for numero, texto in enumerate(arquivo, start=1):
            try:
                dado = json.loads(texto)
            except json.JSONDecodeError:
                ignoradas += 1
                continue
            if not isinstance(dado, dict) or "temp_c" not in dado:
                ignoradas += 1
                continue
            dado["sessao"] = sessao
            dado["linha"] = numero
            brutas.append(dado)
    return brutas, ignoradas


# ---------- T: transformar ----------

def converter(bruta):
    """Converte uma linha bruta nos tipos certos. Devolve (leitura, problemas)."""
    problemas = []
    if None in bruta:  # o csv.DictReader guarda aqui as colunas que sobraram
        return None, [f"{7 + len(bruta[None])} colunas, e o certo é 7 (vírgula no decimal?)"]
    leitura = {"sessao": str(bruta.get("sessao") or "").strip()}
    tipos = {"t_s": int, "temp_c": float, "umid_pct": float, "luz_pct": int}
    for campo, tipo in tipos.items():
        valor = bruta.get(campo)
        try:
            leitura[campo] = tipo(valor)
            if leitura[campo] != leitura[campo]:  # nan não é igual a ele mesmo
                raise ValueError
        except (TypeError, ValueError):
            problemas.append(f"{campo} inválido: {valor!r}")
    for campo in ("ventilador", "alerta"):
        valor = str(bruta.get(campo)).strip()
        if valor not in ("0", "1"):
            problemas.append(f"{campo} devia ser 0 ou 1: {valor!r}")
        else:
            leitura[campo] = valor == "1"
    return leitura, problemas


def validar(leitura, sessoes):
    """Os problemas de uma leitura já convertida (lista vazia se está tudo certo)."""
    problemas = []
    if leitura["sessao"] not in sessoes:
        problemas.append(f"sessão sem início no sessoes.csv: {leitura['sessao']!r}")
    if leitura["t_s"] < 0:
        problemas.append(f"t_s negativo: {leitura['t_s']}")
    for campo, (minimo, maximo) in FAIXAS.items():
        if not minimo <= leitura[campo] <= maximo:
            problemas.append(f"{campo} fora da faixa ({minimo} a {maximo}): {leitura[campo]}")
    return problemas


def calcular_data_hora(inicio, t_s):
    """A data e a hora da leitura: o início da sessão mais t_s segundos."""
    return inicio + timedelta(seconds=t_s)


def transformar(brutas, sessoes):
    """Converte, valida, cria a data_hora e tira as repetidas. Devolve (boas, rejeitadas)."""
    boas, rejeitadas, vistas = [], [], {}
    for bruta in brutas:
        leitura, problemas = converter(bruta)
        if not problemas:
            problemas = validar(leitura, sessoes)
        if not problemas:
            chave = (leitura["sessao"], leitura["t_s"])
            if chave in vistas:
                igual = vistas[chave] == leitura
                problemas = ["linha repetida" if igual else
                             "t_s repetido com outros valores (a placa reiniciou?)"]
            else:
                vistas[chave] = dict(leitura)
        if problemas:
            rejeitadas.append({"linha": bruta.get("linha"), "motivo": "; ".join(problemas)})
            continue
        sessao = sessoes[leitura["sessao"]]
        leitura["data_hora"] = calcular_data_hora(sessao["inicio"], leitura["t_s"])
        leitura["codigo_sessao"] = leitura.pop("sessao")  # FK com o sufixo da tabela
        leitura["local"] = sessao["local"]
        boas.append(leitura)
    return boas, rejeitadas


def gravar_tratado(leituras, caminho):
    """O dado tratado em CSV: com data_hora e com os tipos já conferidos."""
    with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(COLUNAS_PG)
        for leitura in leituras:
            escritor.writerow([leitura["codigo_sessao"], leitura["t_s"],
                               leitura["data_hora"].isoformat(sep=" "), leitura["temp_c"],
                               leitura["umid_pct"], leitura["luz_pct"],
                               int(leitura["ventilador"]), int(leitura["alerta"])])


# ---------- L: carregar no PostgreSQL ----------

def usar_esquema(conexao, esquema):
    conexao.execute(sql.SQL("SET search_path TO {}").format(sql.Identifier(esquema)))


def criar_tabelas(conexao, esquema="estacao"):
    """Cria o esquema e as tabelas (apaga as antigas, inclusive a do BD4/BD5)."""
    conexao.execute(sql.SQL("CREATE SCHEMA IF NOT EXISTS {}").format(sql.Identifier(esquema)))
    usar_esquema(conexao, esquema)
    conexao.execute((PASTA / "sql" / "11_criar_estacao.sql").read_text(encoding="utf-8"))


def carregar_postgres(conexao, leituras, sessoes, jeito="executemany", esquema="estacao"):
    """Grava as sessões e as leituras. Devolve quantas leituras NOVAS entraram.

    executemany: um INSERT por leitura, e o ON CONFLICT pula a que já existe.
    copy: o COPY manda tudo de uma vez (bem mais rápido), mas é tudo ou nada:
          uma leitura repetida derruba a carga inteira.
    """
    usar_esquema(conexao, esquema)
    usadas = sorted({leitura["codigo_sessao"] for leitura in leituras})
    with conexao.cursor() as cursor:
        cursor.executemany(
            "INSERT INTO sessao (codigo, inicio, local) VALUES (%s, %s, %s) "
            "ON CONFLICT (codigo) DO NOTHING",
            [(codigo, sessoes[codigo]["inicio"], sessoes[codigo]["local"]) for codigo in usadas])
        antes = cursor.execute("SELECT count(*) FROM leitura").fetchone()[0]
        linhas = [tuple(leitura[c] for c in COLUNAS_PG) for leitura in leituras]
        if jeito == "copy":
            with cursor.copy(f"COPY leitura ({', '.join(COLUNAS_PG)}) FROM STDIN") as copia:
                for linha in linhas:
                    copia.write_row(linha)
        else:
            cursor.executemany(
                f"INSERT INTO leitura ({', '.join(COLUNAS_PG)}) "
                "VALUES (%s, %s, %s, %s, %s, %s, %s, %s) "
                "ON CONFLICT (codigo_sessao, t_s) DO NOTHING", linhas)
        depois = cursor.execute("SELECT count(*) FROM leitura").fetchone()[0]
    conexao.commit()
    return depois - antes


def contar_postgres(conexao, esquema="estacao"):
    usar_esquema(conexao, esquema)
    return dict(conexao.execute(
        "SELECT codigo_sessao, count(*) FROM leitura GROUP BY codigo_sessao").fetchall())


# ---------- L: carregar no MongoDB ----------

def documento(leitura):
    """Um documento por leitura (o jeito mais simples)."""
    return {c: leitura[c] for c in ["codigo_sessao", "local", "t_s", "data_hora", "temp_c",
                                    "umid_pct", "luz_pct", "ventilador", "alerta"]}


def baldes_por_minuto(leituras):
    """Junta as leituras de cada sessão em um documento por minuto (o "balde").

    Cada balde guarda as leituras do minuto numa lista e um resumo pronto
    (quantas, mínima, máxima, soma das temperaturas, alertas).
    """
    baldes = {}
    for leitura in sorted(leituras, key=lambda x: (x["codigo_sessao"], x["t_s"])):
        minuto = leitura["data_hora"].replace(second=0, microsecond=0)
        chave = (leitura["codigo_sessao"], minuto)
        if chave not in baldes:
            baldes[chave] = {"codigo_sessao": leitura["codigo_sessao"], "local": leitura["local"],
                             "minuto": minuto, "n": 0, "temp_min": leitura["temp_c"],
                             "temp_max": leitura["temp_c"], "temp_soma": 0.0, "alertas": 0,
                             "leituras": []}
        balde = baldes[chave]
        balde["n"] += 1
        balde["temp_min"] = min(balde["temp_min"], leitura["temp_c"])
        balde["temp_max"] = max(balde["temp_max"], leitura["temp_c"])
        balde["temp_soma"] = round(balde["temp_soma"] + leitura["temp_c"], 1)
        balde["alertas"] += int(leitura["alerta"])
        balde["leituras"].append({c: leitura[c] for c in ["t_s", "temp_c", "umid_pct",
                                                          "luz_pct", "ventilador", "alerta"]})
    return list(baldes.values())


def carregar_mongo(banco, leituras, serie_temporal=False):
    """Grava nas coleções leituras (uma por leitura) e leituras_minuto (baldes).

    Devolve quantas leituras NOVAS entraram. O índice único (codigo_sessao, t_s) faz o
    papel do UNIQUE do Postgres: a repetida é recusada e o insert_many segue (ordered=False).
    """
    from pymongo import ASCENDING, ReplaceOne
    from pymongo.errors import BulkWriteError

    banco.leituras.create_index([("codigo_sessao", ASCENDING), ("t_s", ASCENDING)], unique=True)
    banco.leituras.create_index([("data_hora", ASCENDING)])
    try:
        novas = len(banco.leituras.insert_many([documento(x) for x in leituras],
                                               ordered=False).inserted_ids)
    except BulkWriteError as erro:
        novas = erro.details["nInserted"]
    banco.leituras_minuto.create_index([("codigo_sessao", ASCENDING), ("minuto", ASCENDING)],
                                       unique=True)
    banco.leituras_minuto.bulk_write([
        ReplaceOne({"codigo_sessao": b["codigo_sessao"], "minuto": b["minuto"]}, b, upsert=True)
        for b in baldes_por_minuto(leituras)])
    if serie_temporal:
        carregar_serie_temporal(banco, leituras)
    return novas


def carregar_serie_temporal(banco, leituras):
    """A coleção de série temporal do MongoDB (desde a versão 5.0): ele mesmo faz os baldes."""
    if "leituras_ts" not in banco.list_collection_names():
        banco.create_collection("leituras_ts", timeseries={
            "timeField": "data_hora", "metaField": "sessao", "granularity": "seconds"})
    banco.leituras_ts.insert_many([
        {"data_hora": x["data_hora"], "sessao": {"codigo": x["codigo_sessao"], "local": x["local"]},
         "temp_c": x["temp_c"], "umid_pct": x["umid_pct"], "luz_pct": x["luz_pct"],
         "ventilador": x["ventilador"], "alerta": x["alerta"]} for x in leituras])


def contar_mongo(banco):
    return {g["_id"]: g["n"] for g in banco.leituras.aggregate(
        [{"$group": {"_id": "$codigo_sessao", "n": {"$sum": 1}}}])}


# ---------- o programa ----------

def mostrar_rejeitadas(rejeitadas, limite=12):
    for r in rejeitadas[:limite]:
        print(f"  linha {r['linha']}: {r['motivo']}")
    if len(rejeitadas) > limite:
        print(f"  ... e mais {len(rejeitadas) - limite}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--csv", type=Path, default=PASTA / "dados" / "leituras.csv")
    parser.add_argument("--json", type=Path, help="texto da serial (uma linha JSON por leitura)")
    parser.add_argument("--sessao", help="o código da sessão do --json")
    parser.add_argument("--sessoes", type=Path, default=PASTA / "dados" / "sessoes.csv")
    parser.add_argument("--destino", choices=["postgres", "mongo", "os dois"], default="os dois")
    parser.add_argument("--jeito", choices=["executemany", "copy"], default="executemany")
    parser.add_argument("--criar", action="store_true", help="apaga e cria as tabelas antes")
    parser.add_argument("--testar", action="store_true", help="só extrai e transforma")
    parser.add_argument("--tratado", type=Path, help="grava também o CSV tratado")
    parser.add_argument("--esquema", default="estacao", help="esquema do PostgreSQL")
    parser.add_argument("--banco-mongo", help="outro banco do MongoDB (padrão: o do .env)")
    parser.add_argument("--serie-temporal", action="store_true",
                        help="grava também na coleção de série temporal leituras_ts")
    args = parser.parse_args(argv)

    sessoes = ler_sessoes(args.sessoes)
    if args.json:
        if not args.sessao:
            sys.exit("Com --json, diga a sessão: --sessao 2026-12-18-lab2")
        brutas, ignoradas = extrair_json(args.json, args.sessao)
        print(f"Extraí {len(brutas)} leituras de {args.json.name} ({ignoradas} linhas não eram leitura)")
    else:
        brutas = extrair_csv(args.csv)
        print(f"Extraí {len(brutas)} linhas de {args.csv.name}")
    boas, rejeitadas = transformar(brutas, sessoes)
    print(f"Transformei: {len(boas)} boas, {len(rejeitadas)} rejeitadas")
    mostrar_rejeitadas(rejeitadas)
    if boas:
        primeira = boas[0]
        print(f"Primeira: {primeira['codigo_sessao']} t_s={primeira['t_s']} "
              f"-> data_hora {primeira['data_hora']}")
    if args.tratado:
        gravar_tratado(boas, args.tratado)
        print(f"Dado tratado em {args.tratado}")
    if args.testar or not boas:
        return 0

    if args.destino in ("postgres", "os dois"):
        from psycopg.errors import UniqueViolation

        from conectar import conectar
        with conectar() as conexao:
            if args.criar:
                criar_tabelas(conexao, args.esquema)
            inicio = time.perf_counter()
            try:
                novas = carregar_postgres(conexao, boas, sessoes, args.jeito, args.esquema)
            except UniqueViolation as erro:
                sys.exit(f"O COPY parou: {erro.diag.message_detail}\nNada foi gravado (tudo ou "
                         "nada). Para somar leituras novas, use --jeito executemany.")
            segundos = time.perf_counter() - inicio
            print(f"PostgreSQL: {novas} leituras novas ({args.jeito}, {segundos:.2f} s)")
            contagem_pg = contar_postgres(conexao, args.esquema)
    if args.destino in ("mongo", "os dois"):
        from conectar_mongo import conectar_mongo
        cliente, banco = conectar_mongo()
        if args.banco_mongo:
            banco = cliente[args.banco_mongo]
        with cliente:
            if args.criar:
                for nome in ("leituras", "leituras_minuto", "leituras_ts"):
                    banco.drop_collection(nome)
            inicio = time.perf_counter()
            novas = carregar_mongo(banco, boas, args.serie_temporal)
            segundos = time.perf_counter() - inicio
            print(f"MongoDB: {novas} leituras novas ({segundos:.2f} s); "
                  f"{banco.leituras_minuto.count_documents({})} baldes de 1 minuto")
            contagem_mongo = contar_mongo(banco)
    if args.destino == "os dois":
        iguais = contagem_pg == contagem_mongo
        total = sum(contagem_pg.values())
        print(f"Conferência: {total} leituras em {len(contagem_pg)} sessões no Postgres; "
              + ("os dois bancos batem." if iguais else f"NÃO BATEM: {contagem_mongo}"))
        return 0 if iguais else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
