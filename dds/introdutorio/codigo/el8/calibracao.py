"""Capítulo EL8, Passo 5: compara o DHT22 com o instrumento de referência."""
import csv


def media(valores):
    """Devolve a média de uma lista de números."""
    return sum(valores) / len(valores)


def desvio(valores):
    """Devolve o desvio padrão: o quanto os valores se espalham em volta da média."""
    m = media(valores)
    soma = 0
    for v in valores:
        soma = soma + (v - m) ** 2
    return (soma / len(valores)) ** 0.5


def erros(medidas, referencias):
    """Devolve a lista de erros: medida menos referência, leitura por leitura."""
    lista = []
    for i in range(len(medidas)):
        lista.append(round(medidas[i] - referencias[i], 2))
    return lista


def offset(medidas, referencias):
    """Devolve a correção a somar em cada leitura: o contrário do erro médio."""
    return round(-media(erros(medidas, referencias)), 2)


def carregar(caminho):
    """Lê o CSV de comparação e devolve um dicionário de listas de float."""
    colunas = {"dht_temp": [], "ref_temp": [], "dht_umid": [], "ref_umid": []}
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            for nome, lista in colunas.items():
                lista.append(float(linha[nome]))
    return colunas


def relatorio(nome, unidade, medidas, referencias):
    """Mostra o resumo da comparação de uma grandeza."""
    e = erros(medidas, referencias)
    print(f"--- {nome} ({unidade}) ---")
    print(f"Erros: {e}")
    print(f"Erro médio: {media(e):+.2f} {unidade}")
    print(f"Desvio dos erros: {desvio(e):.2f} {unidade}")
    print(f"Offset para corrigir: {offset(medidas, referencias):+.2f} {unidade}")


if __name__ == "__main__":
    dados = carregar("comparacao.csv")
    relatorio("Temperatura", "°C", dados["dht_temp"], dados["ref_temp"])
    relatorio("Umidade", "%", dados["dht_umid"], dados["ref_umid"])
