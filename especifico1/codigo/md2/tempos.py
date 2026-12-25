"""Compara os tempos medidos com o limite do RNF01."""
import csv

LIMITE = 2.0  # segundos, decisão da coordenação (J7)


def carregar(caminho="tempos.csv"):
    """Lê o CSV e devolve uma lista de medições, um dicionário por linha."""
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def percentual_dentro(tempos, limite):
    """Devolve quantos por cento dos tempos ficaram no limite ou abaixo dele."""
    dentro = [tempo for tempo in tempos if tempo <= limite]
    return 100 * len(dentro) / len(tempos)


if __name__ == "__main__":
    tempos = [float(medicao["segundos"]) for medicao in carregar()]
    print(f"{len(tempos)} medições")
    print(f"média: {sum(tempos) / len(tempos):.2f} s")
    print(f"pior: {max(tempos):.1f} s")
    print(f"em até {LIMITE:.0f} s: {percentual_dentro(tempos, LIMITE):.0f}%")
