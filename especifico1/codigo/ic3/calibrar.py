"""Compara dois sensores com um termômetro de referência e calibra um deles."""
import csv


def ler(caminho):
    """Devolve as linhas do CSV, com os números já convertidos."""
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return [{chave: texto if chave == "patamar" else float(texto) for chave, texto in linha.items()}
                for linha in csv.DictReader(arquivo)]


def media(valores):
    return sum(valores) / len(valores)


def erro_medio(lidos, referencias):
    """Quanto o sensor erra, em média, com o sinal: positivo se mostra a mais."""
    return 0.0


def espalhamento(lidos):
    """A distância entre a maior e a menor leitura da mesma temperatura."""
    return 0.0


def calibrar(lido_baixo, certo_baixo, lido_alto, certo_alto):
    """Devolve a e b, para que certo = a * lido + b."""
    return 1.0, 0.0


def corrigir(lido, a, b):
    return a * lido + b


if __name__ == "__main__":
    linhas = ler("medidas.csv")
    grupos = {p: [linha for linha in linhas if linha["patamar"] == p] for p in ("frio", "medio", "quente")}
    for sensor in ("sensor_a", "sensor_b"):
        for patamar, grupo in grupos.items():
            lidos = [linha[sensor] for linha in grupo]
            certos = [linha["referencia"] for linha in grupo]
            print(f"{sensor} {patamar:7} erro {erro_medio(lidos, certos):+.2f}  espalhamento {espalhamento(lidos):.2f}")
    frio, quente = grupos["frio"], grupos["quente"]
    a, b = calibrar(media([x["sensor_a"] for x in frio]), media([x["referencia"] for x in frio]),
                    media([x["sensor_a"] for x in quente]), media([x["referencia"] for x in quente]))
    print(f"sensor_a: certo = {a:.3f} * lido + {b:.3f}")
    print(f"prova no meio: lido 26.0, corrigido {corrigir(26.0, a, b):.2f}, referência 24.50")
