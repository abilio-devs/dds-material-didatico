"""Confere se uma cópia do banco (backup restaurado ou branch do Neon) bate com o original.

"Backup que nunca foi restaurado não é backup." Este programa faz a última parte do teste:
depois de restaurar, ele compara os dois bancos e mostra o que veio e o que faltou.

Rode: python conferir_restauracao.py .env .env.copia
  (cada arquivo tem a sua linha DATABASE_URL=...: o primeiro é o original, o segundo a cópia)

O que ele compara (só lê: nada muda em nenhum dos dois bancos):
1. as tabelas e quantas linhas cada uma tem;
2. as views, as funções, as procedures e os triggers (pelo nome);
3. quantas permissões (GRANT) os perfis têm nas tabelas e views.
"""
import sys

from conectar import conectar

TABELAS = """SELECT table_name FROM information_schema.tables
             WHERE table_schema = current_schema() AND table_type = 'BASE TABLE'
             ORDER BY table_name"""
VIEWS = """SELECT table_name FROM information_schema.views
           WHERE table_schema = current_schema() ORDER BY table_name"""
ROTINAS = """SELECT p.proname || CASE p.prokind WHEN 'p' THEN ' (procedure)' ELSE ' (função)' END
             FROM pg_proc p WHERE p.pronamespace = current_schema()::regnamespace
             ORDER BY 1"""
TRIGGERS = """SELECT c.relname || '.' || t.tgname FROM pg_trigger t
              JOIN pg_class c ON c.oid = t.tgrelid
              WHERE NOT t.tgisinternal AND c.relnamespace = current_schema()::regnamespace
              ORDER BY 1"""
PERMISSOES = """SELECT count(*) FROM information_schema.role_table_grants
                WHERE table_schema = current_schema()
                  AND grantee NOT IN (current_user, 'PUBLIC')
                  AND grantee <> (SELECT pg_get_userbyid(relowner) FROM pg_class
                                  WHERE relname = table_name
                                    AND relnamespace = current_schema()::regnamespace)"""


def inventario(conexao):
    """Lê do banco o que vai ser comparado. Devolve um dicionário."""
    tabelas = [linha[0] for linha in conexao.execute(TABELAS).fetchall()]
    linhas = {}
    for tabela in tabelas:
        consulta = f'SELECT count(*) FROM "{tabela}"'  # o nome vem do catálogo do banco
        linhas[tabela] = conexao.execute(consulta).fetchone()[0]
    return {
        "banco": conexao.execute("SELECT current_database()").fetchone()[0],
        "linhas": linhas,
        "views": [linha[0] for linha in conexao.execute(VIEWS).fetchall()],
        "rotinas": [linha[0] for linha in conexao.execute(ROTINAS).fetchall()],
        "triggers": [linha[0] for linha in conexao.execute(TRIGGERS).fetchall()],
        "permissoes": conexao.execute(PERMISSOES).fetchone()[0],
    }


def comparar(original, copia):
    """Compara dois inventários. Devolve uma lista de (situação, texto)."""
    resultado = []
    for tabela, quantas in original["linhas"].items():
        if tabela not in copia["linhas"]:
            resultado.append(("FALTA", f"tabela {tabela} ({quantas} linhas no original)"))
        elif copia["linhas"][tabela] != quantas:
            texto = (f"tabela {tabela}: {quantas} linhas no original, "
                     f"{copia['linhas'][tabela]} na cópia")
            resultado.append(("DIFERENTE", texto))
    iguais = [t for t in original["linhas"] if copia["linhas"].get(t) == original["linhas"][t]]
    texto = f"{len(iguais)} de {len(original['linhas'])} tabelas com as mesmas linhas"
    resultado.append(("OK", texto))
    for tipo, plural, singular in (("views", "views", "view"),
                                   ("rotinas", "funções e procedures", "rotina"),
                                   ("triggers", "triggers", "trigger")):
        faltam = [nome for nome in original[tipo] if nome not in copia[tipo]]
        for nome in faltam:
            resultado.append(("FALTA", f"{singular} {nome}"))
        presentes = len(original[tipo]) - len(faltam)
        texto = f"{presentes} de {len(original[tipo])} {plural}"
        resultado.append(("OK" if not faltam else "FALTA", texto))
    if copia["permissoes"] != original["permissoes"]:
        texto = (f"permissões dos perfis: {original['permissoes']} no original, "
                 f"{copia['permissoes']} na cópia (se o backup foi feito com "
                 f"--no-privileges, rode o 08_permissoes.sql na cópia)")
        resultado.append(("AVISO", texto))
    else:
        resultado.append(("OK", f"{original['permissoes']} permissões dos perfis"))
    return resultado


def resumo(resultado):
    problemas = sum(1 for situacao, _ in resultado if situacao in ("FALTA", "DIFERENTE"))
    if problemas:
        return f"A cópia NÃO bate com o original: {problemas} problema(s)."
    return "A cópia bate com o original."


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Use: python conferir_restauracao.py .env .env.copia")
    with conectar(sys.argv[1]) as conexao:
        original = inventario(conexao)
    with conectar(sys.argv[2]) as conexao:
        copia = inventario(conexao)
    print(f"Original: {original['banco']} | cópia: {copia['banco']}")
    for situacao, texto in comparar(original, copia):
        print(f"  {situacao:<10} {texto}")
    print(resumo(comparar(original, copia)))
