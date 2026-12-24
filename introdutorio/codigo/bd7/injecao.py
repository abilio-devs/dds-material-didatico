"""SQL injection: por que a consulta NUNCA se monta com f-string (capítulo BD7, Passo 6).

Rode: python injecao.py
Tudo acontece dentro de uma transação desfeita no fim (ROLLBACK): o banco não muda.
"""
from conectar import conectar


def buscar_errado(conexao, sala):
    """ERRADO DE PROPÓSITO: o texto digitado vira parte do comando SQL."""
    comando = f"SELECT numero, descricao FROM chamado WHERE sala = '{sala}'"
    print("  comando enviado:", comando)
    return conexao.execute(comando).fetchall()


def buscar_certo(conexao, sala):
    """CERTO: o comando vai com %s, e o valor vai separado. O banco nunca o lê como SQL."""
    comando = "SELECT numero, descricao FROM chamado WHERE sala = %s"
    return conexao.execute(comando, (sala,)).fetchall()


if __name__ == "__main__":
    with conectar() as conexao, conexao.transaction(force_rollback=True):
        for digitado in ["Biblioteca", "x' OR '1'='1"]:
            print(f"Digitado: {digitado!r}")
            print("  errado:", len(buscar_errado(conexao, digitado)), "linha(s)")
            print("  certo: ", len(buscar_certo(conexao, digitado)), "linha(s)")
        digitado = "x'; DELETE FROM andamento; --"
        print(f"Digitado: {digitado!r}")
        antes = conexao.execute("SELECT count(*) FROM andamento").fetchone()[0]
        print("  certo: ", len(buscar_certo(conexao, digitado)), "linha(s)")
        buscar_errado(conexao, digitado)
        depois = conexao.execute("SELECT count(*) FROM andamento").fetchone()[0]
        print(f"  andamentos antes: {antes} | depois do errado: {depois}")
    print("Tudo desfeito (ROLLBACK): o seu banco não mudou.")
