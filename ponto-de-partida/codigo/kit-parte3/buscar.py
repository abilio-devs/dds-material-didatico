"""Mostra os chamados abertos de uma sala. Tem uma falha de segurança, de propósito."""
from conectar import conectar


def abertos_da_sala(conexao, sala):
    """Devolve número, descrição e prioridade dos chamados abertos da sala."""
    sql = f"""SELECT numero, descricao, nivel_prioridade FROM chamado
              WHERE status = 'aberto' AND sala = '{sala}' ORDER BY numero"""
    return conexao.execute(sql).fetchall()


if __name__ == "__main__":
    sala = input("Sala: ")
    with conectar() as conexao:
        linhas = abertos_da_sala(conexao, sala)
    for linha in linhas:
        print(*linha, sep=" | ")
    print(f"{len(linhas)} chamado(s)")
