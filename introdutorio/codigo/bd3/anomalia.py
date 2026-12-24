"""A mesma correção feita em dois bancos: a planilha numa tabela só e a versão normalizada.

Rode: python anomalia.py
O SQL vem pronto: CREATE TABLE é do capítulo BD4, UPDATE e DELETE do BD6 e JOIN do BD7.
Aqui você só lê o resultado.
"""
import sqlite3

from df import carregar

NOVO_EMAIL = "denise.l@example.com"

PLANILHA = """
CREATE TABLE chamado_planilha (
    numero INTEGER PRIMARY KEY, descricao TEXT, sala TEXT, prioridade TEXT, prazo INTEGER,
    solicitante TEXT, email TEXT, setor TEXT, tecnico TEXT, categoria TEXT, patrimonio TEXT
)
"""

NORMALIZADO = """
CREATE TABLE usuario (
    id_usuario INTEGER PRIMARY KEY, nome TEXT, email TEXT, setor TEXT
);
CREATE TABLE chamado (
    numero INTEGER PRIMARY KEY, descricao TEXT, sala TEXT, prioridade TEXT,
    id_usuario INTEGER REFERENCES usuario (id_usuario)
);
"""


def banco_planilha(csv="chamados_planilha.csv"):
    """Banco em memória com uma tabela só, igual à planilha."""
    con = sqlite3.connect(":memory:")
    con.execute(PLANILHA)
    for linha in carregar(csv):
        con.execute("INSERT INTO chamado_planilha VALUES (:numero, :descricao, :sala, :prioridade,"
                    " :prazo, :solicitante, :email, :setor, :tecnico, :categoria, :patrimonio)",
                    linha)
    return con


def banco_normalizado(csv="chamados_planilha.csv"):
    """Banco em memória com usuario e chamado separados, ligados pela FK id_usuario."""
    con = sqlite3.connect(":memory:")
    con.executescript(NORMALIZADO)
    ids = {}  # nome do solicitante -> id_usuario, na ordem em que aparece
    for linha in carregar(csv):
        nome = linha["solicitante"]
        if nome not in ids:
            ids[nome] = len(ids) + 1
            con.execute("INSERT INTO usuario VALUES (?, ?, ?, ?)",
                        (ids[nome], nome, linha["email"], linha["setor"]))
        con.execute("INSERT INTO chamado VALUES (?, ?, ?, ?, ?)",
                    (linha["numero"], linha["descricao"], linha["sala"], linha["prioridade"],
                     ids[nome]))
    return con


# ---------- a correção do e-mail (anomalia de atualização) ----------

def corrigir_na_planilha(con):
    """A secretária corrigiu o e-mail da Denise só no chamado que estava aberto na tela."""
    con.execute("UPDATE chamado_planilha SET email = ? WHERE numero = 24", (NOVO_EMAIL,))


def corrigir_no_normalizado(con):
    """No normalizado, o e-mail mora numa linha só: a do usuário."""
    con.execute("UPDATE usuario SET email = ? WHERE nome = 'Denise Lopes'", (NOVO_EMAIL,))


def emails_da_denise_planilha(con):
    """Lista de (email, quantos chamados) da Denise."""
    return con.execute("SELECT email, COUNT(*) FROM chamado_planilha "
                       "WHERE solicitante = 'Denise Lopes' GROUP BY email ORDER BY 2 DESC").fetchall()


def emails_da_denise_normalizado(con):
    return con.execute("SELECT u.email, COUNT(*) FROM chamado c "
                       "JOIN usuario u ON u.id_usuario = c.id_usuario "
                       "WHERE u.nome = 'Denise Lopes' GROUP BY u.email").fetchall()


# ---------- apagar o único chamado da Lia (anomalia de exclusão) ----------

def email_da_lia_planilha(con):
    con.execute("DELETE FROM chamado_planilha WHERE numero = 23")
    return con.execute("SELECT DISTINCT email FROM chamado_planilha "
                       "WHERE solicitante = 'Lia Prado'").fetchall()


def email_da_lia_normalizado(con):
    con.execute("DELETE FROM chamado WHERE numero = 23")
    return con.execute("SELECT email FROM usuario WHERE nome = 'Lia Prado'").fetchall()


def mostrar(titulo, emails, lia):
    print(titulo)
    print(f"  e-mails da Denise Lopes depois da correção: {len(emails)}")
    for email, quantos in emails:
        print(f"    {email} ({quantos} chamado(s))")
    print(f"  apagado o chamado 23, e-mails da Lia Prado que sobraram: {len(lia)}")


if __name__ == "__main__":
    planilha = banco_planilha()
    corrigir_na_planilha(planilha)
    mostrar("Planilha (uma tabela só)", emails_da_denise_planilha(planilha),
            email_da_lia_planilha(planilha))
    normal = banco_normalizado()
    corrigir_no_normalizado(normal)
    mostrar("Normalizado (usuario + chamado)", emails_da_denise_normalizado(normal),
            email_da_lia_normalizado(normal))
