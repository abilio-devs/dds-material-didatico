"""Dois técnicos, um CSV: o que acontece quando os dois salvam a fila."""
import shutil

from arquivo import carregar_fila, salvar_fila
from regras import proximo_numero

COPIA = "teste_perda.csv"


def simular(original="chamados.csv", copia=COPIA):
    """Ana e Bruno abrem a mesma fila, cada um abre um chamado e salva.

    Devolve a fila que ficou gravada no arquivo no fim.
    """
    shutil.copy(original, copia)  # trabalha numa cópia, para não estragar o CSV
    fila_ana = carregar_fila(copia)  # Ana abre o programa no PC dela
    fila_bruno = carregar_fila(copia)  # Bruno abre no PC dele, ao mesmo tempo

    fila_ana.append({"numero": proximo_numero(fila_ana), "descricao": "Mouse da Ana",
                     "sala": "204", "prioridade": "baixa", "prazo": 120})
    salvar_fila(fila_ana, copia)

    fila_bruno.append({"numero": proximo_numero(fila_bruno),
                       "descricao": "Projetor do Bruno", "sala": "105",
                       "prioridade": "alta", "prazo": 2})
    salvar_fila(fila_bruno, copia)

    return carregar_fila(copia)


if __name__ == "__main__":
    final = simular()
    print(f"Chamados no arquivo: {len(final)}")
    for chamado in final[-2:]:
        print(chamado["numero"], "|", chamado["descricao"])
