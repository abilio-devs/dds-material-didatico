"""ETL dos chamados: do PostgreSQL (Neon) para o MongoDB (Atlas). Capítulo BD10.

Três etapas, como em todo ETL (o BD11 faz o mesmo com as leituras da estação):
  E (extrair):     lê as tabelas do help desk no Postgres, com o psycopg do BD7;
  T (transformar): monta UM documento por chamado, com os andamentos, os técnicos
                   e os equipamentos embutidos em listas (no Postgres, eram 4 tabelas);
  L (carregar):    grava os documentos na coleção chamados do MongoDB, com o pymongo.

Rode:
  python etl_chamados.py               Postgres (DATABASE_URL) -> MongoDB (MONGODB_URI)
  python etl_chamados.py --json dados  Postgres -> dados/chamados.json e dados/tecnicos.json
                                       (os arquivos que o Compass importa no Passo 2)

As duas strings vêm do .env. Rodar de novo é seguro: a coleção é apagada e recriada,
e o MongoDB fica igual ao Postgres (como o 06_popular.sql faz com o banco do livro).
"""
import sys
from datetime import date, datetime, time
from pathlib import Path

from bson import json_util
from psycopg.rows import dict_row
from pymongo import ASCENDING

from conectar import conectar

SQL_CHAMADOS = """
    SELECT c.numero, c.descricao, c.sala, c.status, c.nivel_prioridade,
           c.data_abertura, c.data_fechamento, cat.nome AS categoria,
           c.id_usuario, u.nome AS nome_usuario, u.setor, c.detalhes_tecnicos
    FROM chamado c
    JOIN usuario u ON u.id_usuario = c.id_usuario
    LEFT JOIN categoria cat ON cat.id_categoria = c.id_categoria
    ORDER BY c.numero"""

SQL_ANDAMENTOS = """
    SELECT numero_chamado, sequencia, data_hora, texto
    FROM andamento ORDER BY numero_chamado, sequencia"""

SQL_TECNICOS_DO_CHAMADO = """
    SELECT ct.numero_chamado, ct.matricula_tecnico, t.nome, ct.data_atendimento
    FROM chamado_tecnico ct
    JOIN tecnico t ON t.matricula = ct.matricula_tecnico
    ORDER BY ct.numero_chamado, ct.data_atendimento, ct.matricula_tecnico"""

SQL_EQUIPAMENTOS_DO_CHAMADO = """
    SELECT ce.numero_chamado, ce.patrimonio_equipamento, e.tipo, ce.observacao
    FROM chamado_equipamento ce
    JOIN equipamento e ON e.patrimonio = ce.patrimonio_equipamento
    ORDER BY ce.numero_chamado, ce.patrimonio_equipamento"""

SQL_TECNICOS = "SELECT matricula, nome, email FROM tecnico ORDER BY matricula"


def para_data_hora(valor):
    """O BSON não tem tipo só de data: um DATE do Postgres vira data e hora (meia-noite)."""
    if isinstance(valor, date) and not isinstance(valor, datetime):
        return datetime.combine(valor, time())
    return valor


def agrupar(linhas):
    """Separa as linhas pelo numero_chamado: {numero: [linha, linha, ...]}."""
    grupos = {}
    for linha in linhas:
        numero = linha.pop("numero_chamado")
        grupos.setdefault(numero, []).append(linha)
    return grupos


def extrair(conexao):
    """E: lê as tabelas e devolve um dicionário com as listas de linhas (dicionários)."""
    cursor = conexao.cursor(row_factory=dict_row)     # cada linha vira um dicionário (LP10)
    return {
        "chamados": cursor.execute(SQL_CHAMADOS).fetchall(),
        "andamentos": agrupar(cursor.execute(SQL_ANDAMENTOS).fetchall()),
        "tecnicos": agrupar(cursor.execute(SQL_TECNICOS_DO_CHAMADO).fetchall()),
        "equipamentos": agrupar(cursor.execute(SQL_EQUIPAMENTOS_DO_CHAMADO).fetchall()),
        "cadastro_tecnicos": cursor.execute(SQL_TECNICOS).fetchall(),
    }


def montar_documento(linha, andamentos, tecnicos, equipamentos):
    """T: um chamado do Postgres vira um documento do MongoDB.

    Campo vazio (NULL) não entra no documento: no MongoDB, o campo que não existe
    é o jeito normal de dizer "não tem". As listas entram sempre, mesmo vazias.
    """
    usuario = {"id_usuario": linha["id_usuario"], "nome": linha["nome_usuario"]}
    if linha["setor"] is not None:
        usuario["setor"] = linha["setor"]
    documento = {
        "numero": linha["numero"],
        "descricao": linha["descricao"],
        "sala": linha["sala"],
        "status": linha["status"],
        "nivel_prioridade": linha["nivel_prioridade"],
        "data_abertura": linha["data_abertura"],
    }
    if linha["data_fechamento"] is not None:
        documento["data_fechamento"] = linha["data_fechamento"]
    if linha["categoria"] is not None:
        documento["categoria"] = linha["categoria"]
    documento["usuario"] = usuario                       # embutido: cópia do nome e do setor
    if linha["detalhes_tecnicos"] is not None:
        documento["detalhes_tecnicos"] = linha["detalhes_tecnicos"]   # o JSONB do BD5, igual
    documento["tecnicos"] = [
        {"matricula_tecnico": t["matricula_tecnico"], "nome": t["nome"],
         "data_atendimento": para_data_hora(t["data_atendimento"])}
        for t in tecnicos]
    documento["equipamentos"] = []
    for e in equipamentos:
        item = {"patrimonio_equipamento": e["patrimonio_equipamento"], "tipo": e["tipo"]}
        if e["observacao"] is not None:
            item["observacao"] = e["observacao"]
        documento["equipamentos"].append(item)
    documento["andamentos"] = [
        {"sequencia": a["sequencia"], "data_hora": a["data_hora"], "texto": a["texto"]}
        for a in andamentos]
    return documento


def transformar(dados):
    """T: todos os chamados viram documentos, na ordem do número."""
    return [montar_documento(linha,
                             dados["andamentos"].get(linha["numero"], []),
                             dados["tecnicos"].get(linha["numero"], []),
                             dados["equipamentos"].get(linha["numero"], []))
            for linha in dados["chamados"]]


def carregar(banco, documentos, cadastro_tecnicos):
    """L: apaga e recria as coleções chamados e tecnicos. Devolve quantos gravou."""
    banco.chamados.drop()
    banco.tecnicos.drop()
    resultado = banco.chamados.insert_many(documentos)
    banco.chamados.create_index([("numero", ASCENDING)], unique=True)
    banco.tecnicos.insert_many([dict(t) for t in cadastro_tecnicos])
    banco.tecnicos.create_index([("matricula", ASCENDING)], unique=True)
    return len(resultado.inserted_ids)


def conferir(conexao, banco):
    """Compara a contagem por status nos dois bancos. Devolve True se bate."""
    no_postgres = dict(conexao.execute(
        "SELECT status, count(*) FROM chamado GROUP BY status").fetchall())
    no_mongo = {grupo["_id"]: grupo["total"] for grupo in banco.chamados.aggregate(
        [{"$group": {"_id": "$status", "total": {"$sum": 1}}}])}
    for status in sorted(no_postgres):
        marca = "ok" if no_postgres[status] == no_mongo.get(status) else "DIFERENTE"
        print(f"  {status:<15} Postgres {no_postgres[status]:>3} | MongoDB "
              f"{no_mongo.get(status, 0):>3}  {marca}")
    return no_postgres == no_mongo


def gravar_json(pasta, documentos, cadastro_tecnicos):
    """Grava os documentos em JSON estendido (as datas viram {"$date": ...})."""
    pasta = Path(pasta)
    pasta.mkdir(exist_ok=True)
    for nome, lista in (("chamados", documentos), ("tecnicos", cadastro_tecnicos)):
        texto = json_util.dumps(lista, indent=2, ensure_ascii=False,
                                json_options=json_util.RELAXED_JSON_OPTIONS)
        (pasta / f"{nome}.json").write_text(texto + "\n", encoding="utf-8")
        print(f"Gravei {len(lista)} documentos em {pasta / (nome + '.json')}")


def main(argumentos):
    with conectar() as conexao:
        dados = extrair(conexao)
        documentos = transformar(dados)
        print(f"Extraí {len(dados['chamados'])} chamados do PostgreSQL.")
        if argumentos[:1] == ["--json"]:
            gravar_json(argumentos[1] if len(argumentos) > 1 else "dados",
                        documentos, dados["cadastro_tecnicos"])
            return
        from conectar_mongo import conectar_mongo  # só quem grava no Atlas precisa
        cliente, banco = conectar_mongo()
        with cliente:
            gravados = carregar(banco, documentos, dados["cadastro_tecnicos"])
            print(f"Gravei {gravados} documentos em {banco.name}.chamados.")
            print("Conferindo (chamados por status):")
            if conferir(conexao, banco):
                print("Os dois bancos batem.")
            else:
                sys.exit("Os dois bancos NÃO batem: confira a mensagem acima.")


if __name__ == "__main__":
    main(sys.argv[1:])
