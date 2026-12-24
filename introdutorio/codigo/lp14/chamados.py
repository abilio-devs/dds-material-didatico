"""Triagem de chamados 1.0: help desk com fila, desfazer, busca e relatório."""
from collections import deque

from arquivo import carregar_fila, salvar_fila
from atendimento import atender, desfazer
from busca import buscar_por_numero, ordenar_por_prazo
from regras import calcular_prazo, classificar, proximo_numero
from relatorio import exportar_json, resumo_por_prioridade

VERSAO = "1.0.0"


def perguntar_sim_ou_nao(pergunta):
    """Repete a pergunta até a resposta ser s ou n. Devolve True para s."""
    resposta = input(pergunta).strip().lower()
    while resposta not in ["s", "n"]:
        resposta = input("Responda só s ou n: ").strip().lower()
    return resposta == "s"


def novo_chamado(numero):
    """Pergunta os dados e devolve um dicionário com o chamado novo."""
    descricao = input("Descreva o problema: ").strip()
    sala = input("Sala: ").strip()
    sala_inteira = perguntar_sim_ou_nao("Afeta a sala inteira? (s/n) ")
    impede = perguntar_sim_ou_nao("Impede alguém de trabalhar? (s/n) ")
    prioridade = classificar(sala_inteira, impede)
    return {
        "numero": numero,
        "descricao": descricao,
        "sala": sala,
        "prioridade": prioridade,
        "prazo": calcular_prazo(prioridade),
    }


def mostrar_fila(fila):
    """Mostra os chamados numerados a partir de 1."""
    if len(fila) == 0:
        print("A fila está vazia.")
    for posicao, chamado in enumerate(fila, start=1):
        print(f"{posicao}. nº {chamado['numero']} [{chamado['prioridade']}] "
              f"{chamado['descricao']} - sala {chamado['sala']} "
              f"(prazo: {chamado['prazo']} h)")


def main():
    fila = deque(carregar_fila())
    historico = []
    print(f"Triagem de chamados {VERSAO}")
    print(f"{len(fila)} chamado(s) carregado(s).")
    while True:
        print("\n1 - Novo | 2 - Ver a fila | 3 - Atender")
        print("4 - Buscar por número | 5 - Ver por prazo")
        print("6 - Desfazer o último atendimento | 7 - Relatório | 0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            fila.append(novo_chamado(proximo_numero(fila)))
            salvar_fila(fila)
            print(f"Chamado salvo. Posição na fila: {len(fila)}")
        elif opcao == "2":
            mostrar_fila(fila)
        elif opcao == "3":
            chamado = atender(fila, historico)
            if chamado is None:
                print("Não há chamados para atender.")
            else:
                salvar_fila(fila)
                print(f"Atendendo: {chamado['descricao']}")
        elif opcao == "4":
            texto = input("Número do chamado: ").strip()
            if not texto.isdigit():
                print("Digite só números.")
            else:
                chamado = buscar_por_numero(fila, int(texto))
                if chamado is None:
                    print("Chamado não encontrado.")
                else:
                    print(f"nº {chamado['numero']}: {chamado['descricao']}, "
                          f"sala {chamado['sala']}, {chamado['prioridade']}")
        elif opcao == "5":
            mostrar_fila(ordenar_por_prazo(fila))
        elif opcao == "6":
            chamado = desfazer(fila, historico)
            if chamado is None:
                print("Nada para desfazer.")
            else:
                salvar_fila(fila)
                print(f"Voltou para o começo da fila: {chamado['descricao']}")
        elif opcao == "7":
            for prioridade, total in resumo_por_prioridade(fila).items():
                print(f"{prioridade}: {total}")
            total = exportar_json(fila)
            print(f"{total} chamado(s) exportado(s) para chamados.json")
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
