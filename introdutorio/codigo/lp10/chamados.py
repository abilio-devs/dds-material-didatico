# chamados.py - chamados guardados em arquivo CSV
# Autor: seu nome - Data: dd/mm/aaaa
import csv
from pathlib import Path

ARQUIVO = "chamados.csv"
CAMPOS = ["descricao", "sala", "prioridade", "prazo"]

# 1. Ao abrir, carrega os chamados que já estavam no arquivo
fila = []
if Path(ARQUIVO).exists():
    with open(ARQUIVO, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            linha["prazo"] = int(linha["prazo"])   # do arquivo, tudo volta como texto
            fila.append(linha)
print(f"{len(fila)} chamado(s) carregado(s) de {ARQUIVO}.")

while True:
    print("\n=== HELP DESK ===")
    print("1 - Novo chamado")
    print("2 - Ver a fila")
    print("3 - Atender o próximo")
    print("4 - Resumo por prioridade")
    print("0 - Sair")
    opcao = input("Opção: ").strip()

    if opcao == "1":
        descricao = input("Descreva o problema: ").strip()
        sala = input("Sala: ").strip()
        prioridade = input("Prioridade (alta/média/baixa): ").strip().lower()
        while prioridade not in ["alta", "média", "baixa"]:
            prioridade = input("Digite alta, média ou baixa: ").strip().lower()
        prazos = {"alta": 2, "média": 24, "baixa": 120}
        chamado = {
            "descricao": descricao,
            "sala": sala,
            "prioridade": prioridade,
            "prazo": prazos[prioridade],
        }
        fila.append(chamado)
        # 2. Depois de cada mudança, grava a fila inteira no arquivo
        with open(ARQUIVO, "w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
            escritor.writeheader()
            escritor.writerows(fila)
        print(f"Chamado registrado e salvo. Posição na fila: {len(fila)}")

    elif opcao == "2":
        if len(fila) == 0:
            print("A fila está vazia.")
        for posicao, chamado in enumerate(fila, start=1):
            print(f"{posicao}. [{chamado['prioridade']}] {chamado['descricao']} "
                  f"- sala {chamado['sala']} (prazo: {chamado['prazo']} h)")

    elif opcao == "3":
        if len(fila) == 0:
            print("Não há chamados para atender.")
        else:
            chamado = fila.pop(0)
            with open(ARQUIVO, "w", encoding="utf-8", newline="") as arquivo:
                escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
                escritor.writeheader()
                escritor.writerows(fila)
            print(f"Atendendo: {chamado['descricao']} ({chamado['prioridade']})")

    elif opcao == "4":
        contagem = {"alta": 0, "média": 0, "baixa": 0}
        for chamado in fila:
            contagem[chamado["prioridade"]] += 1
        for prioridade, quantidade in contagem.items():
            print(f"{prioridade}: {quantidade}")

    elif opcao == "0":
        print("Até logo! Os chamados continuam salvos em", ARQUIVO)
        break

    else:
        print("Opção inválida. Escolha um número do menu.")
