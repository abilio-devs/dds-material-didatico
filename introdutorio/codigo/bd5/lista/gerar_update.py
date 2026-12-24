"""Lista, exercício 12: do dicionário do Python ao comando SQL com JSONB.

Rode: python gerar_update.py fichas.json        (dentro da pasta lista)
Confira: pytest test_gerar_update.py           (os 4 testes devem passar)

Complete as duas funções. Dicas do LP10: json.load lê o arquivo; json.dumps transforma
o dicionário em texto JSON (use ensure_ascii=False para manter os acentos).
"""
import json
import sys


def texto_sql(texto):
    """Põe o texto entre aspas simples para o SQL. Aspas simples de dentro viram duas ('')."""
    # complete aqui


def comando_update(numero, detalhes):
    """Devolve o UPDATE que grava os detalhes (um dicionário) na coluna detalhes_tecnicos do chamado.

    Exemplo: comando_update(901, {"componente": "teclado"}) devolve
    UPDATE chamado SET detalhes_tecnicos = '{"componente": "teclado"}' WHERE numero = 901;
    """
    # complete aqui


if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "fichas.json", encoding="utf-8") as arquivo:
        for item in json.load(arquivo):
            print(comando_update(item["numero"], item["detalhes"]))
