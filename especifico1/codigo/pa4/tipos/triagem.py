"""A triagem do 2º ano, em um arquivo só. É a referência: o Java precisa responder igual."""

PRAZOS = {"alta": 2, "média": 24, "baixa": 120}


def classificar(sala_inteira, impede):
    """Devolve "alta", "média" ou "baixa"."""
    if sala_inteira:
        return "alta"
    if impede:
        return "média"
    return "baixa"


def ler_texto(pergunta):
    """Repete a pergunta até vir algum texto."""
    while True:
        texto = input(pergunta).strip()
        if texto != "":
            return texto
        print("Escreva alguma coisa.")


def ler_inteiro(pergunta):
    """Repete a pergunta até vir um número inteiro, de zero em diante."""
    while True:
        texto = input(pergunta).strip()
        if texto.isdecimal() and len(texto) <= 6:
            return int(texto)
        print("Digite só números, como 3.")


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
    """Mostra os chamados do mais urgente ao menos urgente, e o resumo."""
    atrasados = 0
    for prioridade in ("alta", "média", "baixa"):
        for numero, chamado in enumerate(chamados, start=1):
            if chamado["prioridade"] == prioridade:
                print(f"#{numero} | {chamado['sala']} | {chamado['problema']} | {PRAZOS[prioridade]} h")
                if chamado["horas"] > PRAZOS[prioridade]:
                    atrasados += 1
    total = len(chamados)
    print(f"abertos: {total} | atrasados: {atrasados} | no prazo: {total - atrasados}")


def mostrar_salas(chamados):
    """Mostra quantos chamados cada sala tem."""
    contagem = {}
    for chamado in chamados:
        contagem[chamado["sala"]] = contagem.get(chamado["sala"], 0) + 1
    for sala, quantos in contagem.items():
        print(f"{sala}: {quantos}")


def main():
    """Mostra o menu até a pessoa escolher sair."""
    chamados = []
    print("== Help desk | Escola do Bairro | 07/06/2027 ==")
    while True:
        print("1 abrir | 2 ver a fila | 3 contar por sala | 0 sair")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            sala = ler_texto("Sala: ")
            problema = ler_texto("Problema: ")
            horas = ler_inteiro("Há quantas horas? ")
            sala_inteira = ler_sim_nao("Para a sala inteira? (s/n) ")
            impede = ler_sim_nao("Impede alguém de trabalhar? (s/n) ")
            prioridade = classificar(sala_inteira, impede)
            chamados.append({"sala": sala, "problema": problema, "horas": horas, "prioridade": prioridade})
            print(f"Chamado #{len(chamados)}: prioridade {prioridade}, prazo de {PRAZOS[prioridade]} h")
        elif opcao == "2":
            mostrar_fila(chamados)
        elif opcao == "3":
            mostrar_salas(chamados)
        elif opcao == "0":
            print("Até logo!")
            return
        else:
            print("Escolha 1, 2, 3 ou 0.")


main()
