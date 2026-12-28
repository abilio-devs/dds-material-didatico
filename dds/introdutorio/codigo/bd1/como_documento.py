"""O mesmo chamado como linha de tabela e como documento JSON."""
import json
import sqlite3


def ler_chamado(numero, banco="helpdesk.db"):
    """Devolve o chamado como dicionário, ou None se não existir."""
    conexao = sqlite3.connect(banco)
    conexao.row_factory = sqlite3.Row  # cada linha vira algo parecido com um dicionário
    linha = conexao.execute(
        "SELECT * FROM chamado WHERE numero = ?", (numero,)
    ).fetchone()
    conexao.close()
    if linha is None:
        return None
    return dict(linha)


if __name__ == "__main__":
    chamado = ler_chamado(7)
    print("Como linha:", tuple(chamado.values()))

    # Num banco de documentos, o que é do chamado pode morar dentro dele:
    chamado["solicitante"] = {"nome": "Marta Reis", "setor": "Biblioteca"}
    chamado["comentarios"] = [
        {"autor": "Bruno", "texto": "Senha redefinida, testada com a Marta."},
    ]
    print("Como documento:")
    print(json.dumps(chamado, ensure_ascii=False, indent=2))
