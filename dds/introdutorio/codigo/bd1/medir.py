"""Mede o mesmo filtro com muitos chamados: laço em Python x consulta no banco."""
import csv
import random
import sqlite3
import sys
import time

from arquivo import CAMPOS, carregar_fila
from criar_banco import criar_banco
from filtro_python import filtrar

SALAS = ["204", "105", "Lab 3", "Secretaria", "Biblioteca"]
PRAZOS = {"alta": 2, "média": 24, "baixa": 120}


def gerar_csv(quantidade, caminho="chamados_grande.csv"):
    """Grava um CSV com chamados inventados (sempre os mesmos, por causa da semente)."""
    random.seed(2026)
    with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        escritor.writeheader()
        for numero in range(1, quantidade + 1):
            prioridade = random.choice(list(PRAZOS))
            escritor.writerow({"numero": numero, "descricao": f"Chamado {numero}",
                               "sala": random.choice(SALAS),
                               "prioridade": prioridade, "prazo": PRAZOS[prioridade]})


if __name__ == "__main__":
    quantidade = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    gerar_csv(quantidade)
    criar_banco("chamados_grande.csv", "helpdesk_grande.db")

    inicio = time.perf_counter()
    altas = filtrar(carregar_fila("chamados_grande.csv"), "prioridade", "alta")
    tempo_python = time.perf_counter() - inicio

    inicio = time.perf_counter()
    conexao = sqlite3.connect("helpdesk_grande.db")
    total = conexao.execute(
        "SELECT COUNT(*) FROM chamado WHERE prioridade = 'alta'"
    ).fetchone()[0]
    tempo_banco = time.perf_counter() - inicio

    print(f"{quantidade} chamados")
    print(f"Python (lê o CSV e passa o laço): {len(altas)} altas em {tempo_python:.3f} s")
    print(f"Banco (uma consulta):             {total} altas em {tempo_banco:.3f} s")
