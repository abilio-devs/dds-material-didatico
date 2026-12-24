"""Triagem de chamados 2.0: o programa do LP14, agora gravando e lendo no PostgreSQL.

Rode: python chamados_bd.py
A string de conexão vem do .env (como no conectar.py do BD4). Nada de chamados.csv:
o número do chamado vem do IDENTITY, e a fila é a mesma para todos os técnicos.

As funções recebem a conexão e NÃO fazem commit: quem decide quando gravar é o main.
Assim os testes rodam tudo dentro de uma transação e desfazem no fim.
"""
from conectar import conectar
from regras import classificar

VERSAO = "2.0.0"


def buscar_usuario(conexao, email):
    """Devolve o id_usuario dono do e-mail, ou None se ninguém tem esse e-mail."""
    linha = conexao.execute(
        "SELECT id_usuario FROM usuario WHERE email = %s", (email,)).fetchone()
    return linha[0] if linha else None


def abrir_chamado(conexao, descricao, sala, nivel_prioridade, id_usuario):
    """Grava um chamado novo e devolve o número que o banco deu a ele (RETURNING)."""
    linha = conexao.execute(
        """INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario)
           VALUES (%s, %s, %s, %s)
           RETURNING numero""",
        (descricao, sala, nivel_prioridade, id_usuario)).fetchone()
    return linha[0]


def listar_abertos(conexao):
    """Os chamados abertos, pela urgência (prazo) e, no empate, pela ordem de chegada.

    Devolve uma lista de tuplas (numero, descricao, sala, nivel_prioridade, prazo, usuario).
    """
    return conexao.execute(
        """SELECT c.numero, c.descricao, c.sala, c.nivel_prioridade, p.prazo, u.nome
           FROM chamado c
           JOIN prioridade p ON p.nivel = c.nivel_prioridade
           JOIN usuario u ON u.id_usuario = c.id_usuario
           WHERE c.status = 'aberto'
           ORDER BY p.prazo, c.data_abertura, c.numero""").fetchall()


def relatorio_por_tecnico(conexao):
    """Atendimentos por técnico, do que mais atendeu ao que menos (inclui quem tem zero).

    Devolve uma lista de tuplas (nome, atendimentos).
    """
    return conexao.execute(
        """SELECT t.nome, count(ct.numero_chamado) AS atendimentos
           FROM tecnico t
           LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
           GROUP BY t.matricula, t.nome
           ORDER BY atendimentos DESC, t.nome""").fetchall()


def perguntar_sim_ou_nao(pergunta):
    """Repete a pergunta até a resposta ser s ou n. Devolve True para s (igual ao LP14)."""
    resposta = input(pergunta).strip().lower()
    while resposta not in ["s", "n"]:
        resposta = input("Responda só s ou n: ").strip().lower()
    return resposta == "s"


def novo_chamado(conexao):
    """Pergunta os dados, grava o chamado e devolve o número (ou None se o e-mail não existe)."""
    email = input("Seu e-mail: ").strip().lower()
    id_usuario = buscar_usuario(conexao, email)
    if id_usuario is None:
        print("E-mail não cadastrado. Procure a coordenação.")
        return None
    descricao = input("Descreva o problema: ").strip()
    sala = input("Sala: ").strip()
    sala_inteira = perguntar_sim_ou_nao("Afeta a sala inteira? (s/n) ")
    impede = perguntar_sim_ou_nao("Impede alguém de trabalhar? (s/n) ")
    prioridade = classificar(sala_inteira, impede)
    return abrir_chamado(conexao, descricao, sala, prioridade, id_usuario)


def main():
    with conectar() as conexao:
        print(f"Triagem de chamados {VERSAO} (banco de dados)")
        while True:
            print("\n1 - Novo chamado | 2 - Ver os abertos | 3 - Relatório por técnico | 0 - Sair")
            opcao = input("Opção: ").strip()
            if opcao == "1":
                numero = novo_chamado(conexao)
                if numero is not None:
                    conexao.commit()          # agora sim, gravado de vez
                    print(f"Chamado {numero} aberto. Anote o número.")
            elif opcao == "2":
                abertos = listar_abertos(conexao)
                if not abertos:
                    print("Nenhum chamado aberto.")
                for numero, descricao, sala, prioridade, prazo, usuario in abertos:
                    print(f"nº {numero} [{prioridade}, {prazo} h] {descricao} - sala {sala} ({usuario})")
            elif opcao == "3":
                for nome, total in relatorio_por_tecnico(conexao):
                    print(f"{nome:<16} {total:>3}")
            elif opcao == "0":
                print("Até logo!")
                break
            else:
                print("Opção inválida.")


if __name__ == "__main__":
    main()
