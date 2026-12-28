"""Confere os perfis de acesso do help desk (capítulo BD8): cada perfil pode o que deve, e só.

Rode: python conferir_permissoes.py
  ou: python conferir_permissoes.py --perfil tecnico_role     (só um perfil ou uma pessoa)

Como funciona:
1. O programa conecta no SEU banco com o .env (como o dono, neondb_owner) e lê a lista de
   testes do permissoes.json: para cada perfil, comandos que ele PODE e que ele NÃO PODE rodar.
2. Para cada teste, ele "veste" o perfil (SET ROLE), roda o comando e vê a resposta do banco:
   - OK      o banco fez o que devia (deixou o que pode, recusou o que não pode);
   - FALTA   o perfil devia poder, e o banco recusou ("permission denied"): falta um GRANT;
   - A MAIS  o perfil não devia poder, e o banco deixou: sobra permissão (falta um REVOKE).
3. Para cada pessoa (papel com LOGIN), ele confere se ela tem LOGIN, se está no perfil certo e
   se não recebeu permissão direto (permissão vai no perfil, nunca na pessoa).
4. Tudo roda dentro de uma transação desfeita no fim (ROLLBACK): os INSERT, UPDATE e DELETE
   dos testes nunca ficam gravados. O seu banco não muda.
"""
import json
import sys
from pathlib import Path

import psycopg
from psycopg import sql

PASTA = Path(__file__).parent


def papel(conexao, nome):
    """Os atributos do papel (dicionário) ou None, se ele não existe."""
    linha = conexao.execute(
        """SELECT rolcanlogin, rolsuper, rolcreaterole, rolcreatedb
           FROM pg_roles WHERE rolname = %s""", (nome,)).fetchone()
    if linha is None:
        return None
    return dict(zip(("login", "super", "cria_papel", "cria_banco"), linha, strict=True))


def vestir(conexao, perfil):
    """SET ROLE no perfil (o banco recusa se o dono não estiver no perfil)."""
    conexao.execute(sql.SQL("SET ROLE {}").format(sql.Identifier(perfil)))


def tentar(conexao, perfil, comando):
    """Roda o comando vestindo o perfil, num SAVEPOINT desfeito no fim.

    Devolve ("deixou", None), ("recusou", mensagem) ou ("erro", mensagem).
    Um erro que não é de permissão (uma chave repetida, por exemplo) quer dizer que a
    permissão passou: o banco só confere os dados depois de conferir a permissão.
    """
    try:
        with conexao.transaction(force_rollback=True):
            vestir(conexao, perfil)
            conexao.execute(comando)
    except psycopg.errors.InsufficientPrivilege as erro:
        return "recusou", erro.diag.message_primary
    except (psycopg.errors.UndefinedTable, psycopg.errors.UndefinedColumn) as erro:
        return "erro", erro.diag.message_primary
    except psycopg.Error:
        return "deixou", None
    return "deixou", None


def conferir_perfil(conexao, nome, regra):
    """Confere um perfil (papel de grupo). Devolve [(situação, texto)]."""
    atributos = papel(conexao, nome)
    if atributos is None:
        return [("NÃO EXISTE", f"crie o perfil: CREATE ROLE {nome} NOLOGIN;")]
    linhas = []
    if atributos["login"]:
        linhas.append(("A MAIS", "o perfil tem LOGIN: perfil é grupo, ninguém entra como ele"))
    try:
        with conexao.transaction(force_rollback=True):
            vestir(conexao, nome)
    except psycopg.errors.InsufficientPrivilege:
        return linhas + [("ERRO", f"não consegui vestir o perfil. Rode: GRANT {nome} TO CURRENT_USER;")]
    for esperado, comando in regra["testes"]:
        resultado, mensagem = tentar(conexao, nome, comando)
        rotulo = "pode    " if esperado == "pode" else "não pode"
        if resultado == "erro":
            linhas.append(("ERRO", f"{rotulo} {comando}\n           -> {mensagem}"))
        elif (resultado == "deixou") == (esperado == "pode"):
            linhas.append(("OK", f"{rotulo} {comando}"))
        elif esperado == "pode":
            linhas.append(("FALTA", f"{rotulo} {comando}\n           -> o banco recusou: {mensagem}"))
        else:
            linhas.append(("A MAIS", f"{rotulo} {comando}\n           -> o banco deixou!"))
    return linhas


def conferir_pessoa(conexao, nome, regra):
    """Confere uma pessoa (papel com LOGIN). Devolve [(situação, texto)]."""
    atributos = papel(conexao, nome)
    if atributos is None:
        return [("NÃO EXISTE", f"crie a pessoa: CREATE ROLE {nome} LOGIN;")]
    linhas = [("OK", "tem LOGIN") if atributos["login"]
              else ("FALTA", f"não tem LOGIN: ALTER ROLE {nome} LOGIN;")]
    if atributos["super"] or atributos["cria_papel"] or atributos["cria_banco"]:
        linhas.append(("A MAIS", "pode criar papel ou banco: isso é só para quem administra"))
    for perfil in regra["perfis"]:
        membro = conexao.execute(
            "SELECT pg_has_role(%s, %s, 'MEMBER')", (nome, perfil)).fetchone()[0] \
            if papel(conexao, perfil) else False
        linhas.append(("OK", f"está no perfil {perfil}") if membro
                      else ("FALTA", f"não está no perfil {perfil}: GRANT {perfil} TO {nome};"))
    diretas = conexao.execute(
        """SELECT table_name, privilege_type FROM information_schema.role_table_grants
           WHERE grantee = %s ORDER BY table_name, privilege_type""", (nome,)).fetchall()
    if diretas:
        lista = ", ".join(f"{tipo} em {tabela}" for tabela, tipo in diretas)
        linhas.append(("A MAIS", f"permissão direto na pessoa ({lista}): mova para o perfil"))
    else:
        linhas.append(("OK", "nenhuma permissão direto na pessoa"))
    return linhas


def conferir(conexao, regras, so=None):
    """Confere todos os perfis e pessoas do permissoes.json. Devolve {nome: [(situação, texto)]}."""
    resultado = {}
    with conexao.transaction(force_rollback=True):
        for nome, regra in regras["papeis"].items():
            if so and nome != so:
                continue
            funcao = conferir_pessoa if regra["tipo"] == "pessoa" else conferir_perfil
            resultado[nome] = funcao(conexao, nome, regra)
    return resultado


def contar(resultado):
    """Quantos OK, FALTA, A MAIS, ERRO e NÃO EXISTE."""
    contagem = {"OK": 0, "FALTA": 0, "A MAIS": 0, "ERRO": 0, "NÃO EXISTE": 0}
    for linhas in resultado.values():
        for situacao, _ in linhas:
            contagem[situacao] += 1
    return contagem


def imprimir(resultado, regras):
    for nome, linhas in resultado.items():
        regra = regras["papeis"][nome]
        print(f"\n{nome} ({regra['tipo']}, {regra['onde']})")
        for situacao, texto in linhas:
            print(f"  {situacao:<10} {texto}")
    contagem = contar(resultado)
    print("\nResumo: " + ", ".join(f"{valor} {chave}" for chave, valor in contagem.items()))


if __name__ == "__main__":
    from conectar import conectar

    argumentos = sys.argv[1:]
    so = argumentos[argumentos.index("--perfil") + 1] if "--perfil" in argumentos else None
    regras = json.loads((PASTA / "permissoes.json").read_text(encoding="utf-8"))
    with conectar() as conexao:
        banco, usuario = conexao.execute("SELECT current_database(), current_user").fetchone()
        print(f"Conferindo permissões no banco {banco}, como {usuario}. Nada fica gravado.")
        resultado = conferir(conexao, regras, so)
    if so and not resultado:
        sys.exit(f"Não conheço o perfil {so}: confira o nome (veja o permissoes.json).")
    imprimir(resultado, regras)
