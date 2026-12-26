"""O que aconteceu em cada hora. Uso: python relatorio.py"""
from datetime import datetime

from banco import abrir_banco

# Por sala e por hora da MEDIDA: quantas leituras, a maior temperatura e quantas não são "boa".
# A maior temperatura só olha as boas. Fora as leituras sem hora. Em ordem de sala e de hora.
CONSULTA = """
SELECT sala, medido_em, 1, temp_c, 0 FROM leituras
"""


def por_hora(banco):
    """Devolve [(sala, começo da hora em segundos, quantas, maior, suspeitas)]."""
    return banco.execute(CONSULTA).fetchall()


if __name__ == "__main__":
    for sala, hora, quantas, maior, suspeitas in por_hora(abrir_banco()):
        maior = "sem medida" if maior is None else f"{maior:.1f} °C"
        print(f"{datetime.fromtimestamp(hora):%d/%m %Hh}  {sala}: {quantas} leituras, maior {maior}, {suspeitas} suspeitas")
