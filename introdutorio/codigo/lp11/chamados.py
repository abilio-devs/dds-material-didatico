"""Help desk: fila de chamados com menu, guardada em CSV."""
from regras import calcular_prazo, classificar
from arquivo import carregar_fila, salvar_fila


def perguntar_sim_ou_nao(pergunta):
    """Repete a pergunta até a resposta ser s ou n. Devolve True para s."""
    resposta = input(pergunta).strip().lower()
    while resposta not in ["s", "n"]:
        resposta = input("Responda só s ou n: ").strip().lower()
    return resposta == "s"


def novo_chamado():
    """Pergunta os dados e devolve um dicionário com o chamado novo."""
    descricao = input("Descreva o problema: ").strip()
    sala = input("Sala: ").strip()
    sala_inteira = perguntar_sim_ou_nao("Afeta a sala inteira? (s/n) ")
    impede = perguntar_sim_ou_nao("Impede alguém de trabalhar? (s/n) ")
    prioridade = classificar(sala_inteira, impede)
    return {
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
        print(f"{posicao}. [{chamado['prioridade']}] {chamado['descricao']} "
              f"- sala {chamado['sala']} (prazo: {chamado['prazo']} h)")


def main():
    fila = carregar_fila()
    print(f"{len(fila)} chamado(s) carregado(s).")
    while True:
        print("\n1 - Novo chamado | 2 - Ver a fila | 3 - Atender | 0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            fila.append(novo_chamado())
            salvar_fila(fila)
            print(f"Chamado salvo. Posição na fila: {len(fila)}")
        elif opcao == "2":
            mostrar_fila(fila)
        elif opcao == "3":
            if len(fila) == 0:
                print("Não há chamados para atender.")
            else:
                chamado = fila.pop(0)
                salvar_fila(fila)
                print(f"Atendendo: {chamado['descricao']}")
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
