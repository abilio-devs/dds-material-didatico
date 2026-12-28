"""Triagem de chamados: recebe os pedidos do laboratório e organiza a fila."""
from regras import PRAZOS, classificar


def ler_texto(pergunta):
    """Repete a pergunta até vir algum texto."""
    while True:
        texto = input(pergunta).strip()
        if texto != "":
            return texto
        print("Escreva alguma coisa.")


def ler_sim_nao(pergunta):
    """Repete a pergunta até vir s ou n."""
    while True:
        texto = input(pergunta).strip().lower()
        if texto == "s":
            return True
        if texto == "n":
            return False
        print("Responda s ou n.")


def mostrar_fila(chamados):
    """Mostra os chamados do mais urgente ao menos urgente."""
    for prioridade in ("alta", "média", "baixa"):
        for chamado in chamados:
            if chamado["prioridade"] == prioridade:
                print(f"#{chamado['numero']} | {chamado['sala']} | {chamado['problema']} | {prioridade}")


def main():
    """Mostra o menu até a pessoa escolher sair."""
    chamados = []
    print("== Help desk do laboratório ==")
    while True:
        print("1 abrir | 2 ver a fila | 0 sair")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            sala = ler_texto("Sala: ")
            problema = ler_texto("Problema: ")
            sala_inteira = ler_sim_nao("Para a sala inteira? (s/n) ")
            impede = ler_sim_nao("Impede alguém de trabalhar? (s/n) ")
            prioridade = classificar(sala_inteira, impede)
            numero = len(chamados) + 1
            chamados.append({"numero": numero, "sala": sala, "problema": problema, "prioridade": prioridade})
            print(f"Chamado #{numero}: prioridade {prioridade}, prazo de {PRAZOS[prioridade]} h")
        elif opcao == "2":
            mostrar_fila(chamados)
        elif opcao == "0":
            print("Até logo!")
            return
        else:
            print("Escolha 1, 2 ou 0.")


if __name__ == "__main__":
    main()
