"""A porta de entrada da central. Traga do seu receptor.py, do IC7, e adapte: agora há mais colunas."""
import json

CAMPOS = ("id", "partida", "seq", "sala", "temp_c", "qualidade", "medido_em", "chegou_em")   # a ordem da tabela


def receber(banco, texto, agora):
    """Devolve (resultado, leitura): "nova", "repetida" ou "estragada". Na estragada, a leitura é None.

    Estragada é a que não é JSON, a que não tem algum dos campos e a que tem temp_c ou medido_em que não são número.
    medido_em pode ser null. Nunca para o programa.
    """
    leitura = json.loads(texto)
    leitura["chegou_em"] = agora
    banco.execute("INSERT INTO leituras VALUES (?, ?, ?, ?, ?, ?, ?, ?)", [leitura[campo] for campo in CAMPOS])
    return "nova", leitura
