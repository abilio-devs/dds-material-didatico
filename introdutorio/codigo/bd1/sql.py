"""Mini cliente SQL do help desk: digite um comando e veja a resposta do banco."""
import sqlite3
import sys


def executar(conexao, comando):
    """Roda um comando SQL. Devolve (colunas, linhas).

    Num comando que não é consulta, colunas fica vazia e linhas
    traz quantas linhas foram alteradas.
    """
    cursor = conexao.execute(comando)
    if cursor.description is None:
        return [], cursor.rowcount
    colunas = [coluna[0] for coluna in cursor.description]
    return colunas, cursor.fetchall()


def mostrar(colunas, linhas):
    """Mostra o resultado como tabela, com o total de linhas no fim."""
    if not colunas:  # não era consulta: BEGIN, COMMIT, INSERT, UPDATE...
        print("OK" if linhas < 0 else f"OK, {linhas} linha(s) alterada(s)")
        return
    print(" | ".join(colunas))
    for linha in linhas:
        print(" | ".join(str(valor) for valor in linha))
    print(f"({len(linhas)} linha(s))")


def main(banco):
    # isolation_level=None: cada comando vale na hora, a não ser depois de BEGIN
    conexao = sqlite3.connect(banco, timeout=3, isolation_level=None)
    print(f"Conectado a {banco}. Termine cada comando com ; e digite sair para sair.")
    while True:
        comando = input("sql> ").strip()
        if comando.lower() == "sair":
            break
        if comando == "":
            continue
        try:
            mostrar(*executar(conexao, comando))
        except sqlite3.Error as erro:
            print(f"Erro do banco: {erro}")
    conexao.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "helpdesk.db")
