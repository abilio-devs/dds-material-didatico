"""Confere se as tabelas criadas no PostgreSQL batem com o modelo lógico do BD3.

Rode: python conferir_banco.py logico.json
  ou: python conferir_banco.py lista/academia_logico.json --esquema academia
O programa conecta com a string do .env (veja conectar.py), lê o catálogo do banco
(as tabelas que o próprio PostgreSQL descreve) e compara com o JSON: tabelas, colunas,
PK e FK. Depois dá avisos de modelo físico (tipos) e mostra a ficha de cada tabela.
Cada linha começa com OK, ATENÇÃO (vale olhar de novo) ou FALTA (está errado).
"""
import json
import re
import sys

# O catálogo do PostgreSQL: colunas, PKs e FKs das tabelas de um esquema.
SQL_COLUNAS = """
SELECT c.relname, a.attname, format_type(a.atttypid, a.atttypmod),
       NOT a.attnotnull, pg_get_expr(d.adbin, d.adrelid), a.attidentity <> ''
FROM pg_class AS c
JOIN pg_namespace AS n ON n.oid = c.relnamespace
JOIN pg_attribute AS a ON a.attrelid = c.oid AND a.attnum > 0 AND NOT a.attisdropped
LEFT JOIN pg_attrdef AS d ON d.adrelid = c.oid AND d.adnum = a.attnum
WHERE n.nspname = %s AND c.relkind = 'r'
ORDER BY c.oid, a.attnum
"""
SQL_PKS = """
SELECT c.relname, array_agg(a.attname ORDER BY k.ordem)
FROM pg_constraint AS con
JOIN pg_class AS c ON c.oid = con.conrelid
JOIN pg_namespace AS n ON n.oid = c.relnamespace
CROSS JOIN unnest(con.conkey) WITH ORDINALITY AS k(num, ordem)
JOIN pg_attribute AS a ON a.attrelid = c.oid AND a.attnum = k.num
WHERE n.nspname = %s AND con.contype = 'p'
GROUP BY c.relname
"""
SQL_FKS = """
SELECT c.relname, a.attname, r.relname
FROM pg_constraint AS con
JOIN pg_class AS c ON c.oid = con.conrelid
JOIN pg_class AS r ON r.oid = con.confrelid
JOIN pg_namespace AS n ON n.oid = c.relnamespace
JOIN pg_attribute AS a ON a.attrelid = c.oid AND a.attnum = con.conkey[1]
WHERE n.nspname = %s AND con.contype = 'f'
"""

CODIGO = re.compile(r"(cpf|cnpj|cep|telefone|celular|placa|patrimonio|matricula)")
CURTO = {"character varying": "varchar", "timestamp without time zone": "timestamp",
         "character": "char", "double precision": "double"}


def carregar(caminho):
    """Lê o modelo lógico do arquivo JSON (o mesmo formato do BD3)."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def ler_banco(conexao, esquema="public"):
    """Lê o catálogo do banco e devolve no formato do logico.json, mais os detalhes físicos."""
    tabelas = {}
    for tabela, coluna, tipo, vazio, padrao, identidade in conexao.execute(SQL_COLUNAS, (esquema,)):
        t = tabelas.setdefault(tabela, {"pk": [], "colunas": [], "fk": {}, "tipos": {},
                                        "vazio": {}, "padrao": {}})
        t["colunas"].append(coluna)
        t["tipos"][coluna] = tipo
        t["vazio"][coluna] = vazio
        t["padrao"][coluna] = "identity" if identidade else padrao
    for tabela, colunas in conexao.execute(SQL_PKS, (esquema,)):
        if tabela in tabelas:
            tabelas[tabela]["pk"] = list(colunas)
    for tabela, coluna, alvo in conexao.execute(SQL_FKS, (esquema,)):
        if tabela in tabelas:
            tabelas[tabela]["fk"][coluna] = alvo
    return {"tabelas": tabelas}


def curto(tipo):
    """character varying(10) -> varchar(10); timestamp without time zone -> timestamp."""
    for longo, abreviado in CURTO.items():
        if tipo.startswith(longo):
            return abreviado + tipo[len(longo):]
    return tipo


# ---------- o banco bate com o modelo lógico? ----------

def comparar_tabela(nome, modelo, banco):
    mensagens = []
    faltam = [c for c in modelo["colunas"] if c not in banco["colunas"]]
    sobram = [c for c in banco["colunas"] if c not in modelo["colunas"]]
    for coluna in faltam:
        mensagens.append(f"FALTA: em {nome}, a coluna {coluna} não existe no banco")
    for coluna in sobram:
        mensagens.append(f"ATENÇÃO: em {nome}, a coluna {coluna} está no banco e não no modelo")
    if not faltam and not sobram:
        mensagens.append(f"OK: {nome} tem as {len(modelo['colunas'])} colunas do modelo")
    pk_modelo, pk_banco = modelo.get("pk", []), banco["pk"]
    if not pk_banco:
        mensagens.append(f"FALTA: {nome} foi criada sem PRIMARY KEY")
    elif set(pk_banco) != set(pk_modelo):
        mensagens.append(f"FALTA: a PK de {nome} no banco é {' + '.join(pk_banco)}, "
                         f"mas no modelo é {' + '.join(pk_modelo)}")
    else:
        mensagens.append(f"OK: {nome} tem PK: {' + '.join(pk_banco)}")
    for coluna, alvo in modelo.get("fk", {}).items():
        no_banco = banco["fk"].get(coluna)
        if no_banco == alvo:
            mensagens.append(f"OK: em {nome}, {coluna} REFERENCES {alvo}")
        elif no_banco:
            mensagens.append(f"FALTA: em {nome}, {coluna} aponta para {no_banco}, "
                             f"mas no modelo aponta para {alvo}")
        elif coluna in banco["colunas"]:
            mensagens.append(f"FALTA: em {nome}, a coluna {coluna} existe, mas sem "
                             f"REFERENCES {alvo}: o banco não confere essa FK")
    for coluna, alvo in banco["fk"].items():
        if coluna not in modelo.get("fk", {}) and coluna in modelo["colunas"]:
            mensagens.append(f"ATENÇÃO: em {nome}, {coluna} REFERENCES {alvo} no banco, "
                             "mas não é FK no modelo")
    return mensagens


def avisos_fisicos(nome, tabela, todas):
    """Tipos que costumam dar problema depois. Não é erro: é para olhar de novo."""
    avisos = []
    tipos, pk = tabela["tipos"], tabela["pk"]
    for coluna in tabela["colunas"]:
        tipo = tipos[coluna]
        if (coluna == "data" or coluna.startswith("data_")) and not tipo.startswith(("date", "timestamp")):
            avisos.append(f"ATENÇÃO (físico): em {nome}, {coluna} é {curto(tipo)}: data guardada "
                          "como texto não faz conta de dias. Use DATE ou TIMESTAMP")
        if tipo == "character varying":
            avisos.append(f"ATENÇÃO (físico): em {nome}, {coluna} é VARCHAR sem tamanho. "
                          "Dê um limite, VARCHAR(n), ou use TEXT")
        if tipo in ("real", "double precision"):
            avisos.append(f"ATENÇÃO (físico): em {nome}, {coluna} é {tipo}, que guarda valor "
                          "aproximado. Para dinheiro e medida com casas certas, use NUMERIC(p,s)")
        numero = tipo in ("integer", "bigint", "smallint") or tipo.startswith("numeric")
        if CODIGO.search(coluna) and numero:
            avisos.append(f"ATENÇÃO (físico): em {nome}, {coluna} é {curto(tipo)}, mas é código, "
                          "não quantidade: zero à esquerda some e ninguém soma CPF. Use VARCHAR")
    for coluna, alvo in tabela["fk"].items():
        alvo_t = todas.get(alvo)
        if alvo_t and len(alvo_t["pk"]) == 1:
            tipo_pk = alvo_t["tipos"][alvo_t["pk"][0]]
            if tipos[coluna] != tipo_pk:
                avisos.append(f"ATENÇÃO (físico): em {nome}, a FK {coluna} é {curto(tipos[coluna])} "
                              f"e a PK de {alvo} é {curto(tipo_pk)}. FK e PK devem ter o mesmo tipo")
    comuns = [c for c in tabela["colunas"] if c not in pk]
    if len(comuns) >= 2 and all(tabela["vazio"][c] for c in comuns):
        avisos.append(f"ATENÇÃO (físico): em {nome}, só a PK é obrigatória. Pergunte coluna por "
                      "coluna: esse dado pode faltar? Se não pode, NOT NULL")
    return avisos


def comparar(logico, banco):
    """Todas as mensagens, na ordem do modelo lógico."""
    mensagens = []
    tabelas_banco = banco["tabelas"]
    for nome, modelo in logico["tabelas"].items():
        if nome not in tabelas_banco:
            mensagens.append(f"FALTA: a tabela {nome} não existe no banco")
            continue
        mensagens += comparar_tabela(nome, modelo, tabelas_banco[nome])
    for nome in tabelas_banco:
        if nome not in logico["tabelas"]:
            mensagens.append(f"ATENÇÃO: a tabela {nome} está no banco e não no modelo")
    for nome, tabela in tabelas_banco.items():
        mensagens += avisos_fisicos(nome, tabela, tabelas_banco)
    return mensagens


def resumo(banco):
    tabelas = banco["tabelas"].values()
    total_fk = sum(len(t["fk"]) for t in tabelas)
    compostas = sum(1 for t in tabelas if len(t["pk"]) > 1)
    obrigatorias = sum(1 for t in tabelas for c in t["colunas"] if not t["vazio"][c])
    return (f"Resumo do banco: {len(banco['tabelas'])} tabela(s), {total_fk} FK(s), "
            f"{compostas} PK(s) composta(s), {obrigatorias} coluna(s) NOT NULL")


def ficha(banco):
    """O modelo físico, tabela por tabela, para colar no docs/modelo_fisico.md."""
    linhas = []
    for nome, t in banco["tabelas"].items():
        linhas.append(nome)
        largura = max(len(c) for c in t["colunas"])
        for coluna in t["colunas"]:
            marcas = []
            if coluna in t["pk"]:
                marcas.append("PK")
            elif not t["vazio"][coluna]:
                marcas.append("NOT NULL")
            if coluna in t["fk"]:
                marcas.append("FK→" + t["fk"][coluna])
            padrao = t["padrao"][coluna]
            if padrao == "identity":
                marcas.append("IDENTITY")
            elif padrao:
                marcas.append("DEFAULT " + padrao.split("::")[0])
            linhas.append(f"  {coluna.ljust(largura)}  {curto(t['tipos'][coluna]).ljust(12)}  "
                          f"{', '.join(marcas)}".rstrip())
    return linhas


if __name__ == "__main__":
    from conectar import conectar

    argumentos = sys.argv[1:]
    esquema = "public"
    if "--esquema" in argumentos:
        posicao = argumentos.index("--esquema")
        esquema = argumentos[posicao + 1]
        del argumentos[posicao:posicao + 2]
    logico = carregar(argumentos[0] if argumentos else "logico.json")
    with conectar() as conexao:
        banco = ler_banco(conexao, esquema)
    if not banco["tabelas"]:
        sys.exit(f"O esquema {esquema} não tem nenhuma tabela. Rodou o script de criação?")
    for mensagem in comparar(logico, banco):
        print(mensagem)
    print(resumo(banco))
    print("Ficha do modelo físico:")
    for linha in ficha(banco):
        print("  " + linha)
