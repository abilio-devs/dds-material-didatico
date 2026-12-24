"""Faz o vetor de um texto NOVO com o mesmo método dos 80 chamados do livro (capítulo BD12).

Rode: python vetor_texto.py "Projetor da sala 105 desligando sozinho"

É Python puro (listas, dicionários e funções: LP9, LP10 e LP11), sem instalar nada.
Ele lê o dados/modelo_vetores.json (o vocabulário das 80 descrições, o peso de cada palavra
e as 32 direções) e repete as contas que geraram o dados/vetores_chamados.csv:
  1. limpa o texto (minúsculas, sem acento) e separa as palavras;
  2. dá um peso a cada palavra conhecida (TF-IDF): palavra rara pesa mais;
  3. projeta esses pesos nas 32 direções e deixa o vetor com tamanho 1.
Limite honesto: só as palavras que aparecem nos 80 chamados contam. "Datashow" e "beamer"
não existem no vocabulário: para este método, elas não querem dizer nada.
"""
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

PASTA = Path(__file__).parent
PALAVRA = re.compile(r"\b\w\w+\b")   # duas letras ou mais, como o scikit-learn


def carregar_modelo(caminho=PASTA / "dados" / "modelo_vetores.json"):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def sem_acento(texto):
    """'Não' vira 'nao': separa a letra do acento (NFKD) e joga o acento fora."""
    separado = unicodedata.normalize("NFKD", texto)
    return "".join(letra for letra in separado if not unicodedata.combining(letra))


def palavras(texto, vazias=()):
    """As palavras do texto, minúsculas e sem acento, sem as palavras vazias."""
    return [p for p in PALAVRA.findall(sem_acento(texto.lower())) if p not in vazias]


def normalizar(vetor):
    """O mesmo vetor com tamanho (norma) 1. O vetor só de zeros fica como está."""
    tamanho = math.sqrt(sum(x * x for x in vetor))
    return [x / tamanho for x in vetor] if tamanho else list(vetor)


def vetor_do_texto(texto, modelo):
    """O vetor de 32 números do texto, com 4 casas. Devolve (vetor, palavras desconhecidas)."""
    vocabulario, idf = modelo["vocabulario"], modelo["idf"]
    contagem, desconhecidas = {}, []
    for palavra in palavras(texto, modelo["palavras_vazias"]):
        if palavra in vocabulario:
            contagem[palavra] = contagem.get(palavra, 0) + 1
        elif palavra not in desconhecidas:
            desconhecidas.append(palavra)
    pesos = [0.0] * len(idf)
    for palavra, vezes in contagem.items():
        indice = vocabulario[palavra]
        pesos[indice] = (1 + math.log(vezes)) * idf[indice]
    pesos = normalizar(pesos)
    vetor = [sum(p * c for p, c in zip(pesos, direcao)) for direcao in modelo["componentes"]]
    vetor = [round(x, 4) + 0.0 for x in normalizar(vetor)]   # + 0.0 troca -0.0 por 0.0
    return vetor, desconhecidas


def como_texto(vetor):
    """O vetor no formato do pgvector: [0.1234,-0.0567,...]."""
    return "[" + ",".join(f"{x:.4f}" for x in vetor) + "]"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python vetor_texto.py "texto do chamado"')
    texto = " ".join(sys.argv[1:])
    vetor, desconhecidas = vetor_do_texto(texto, carregar_modelo())
    if desconhecidas:
        print("Palavras que o modelo não conhece (não contam):", ", ".join(desconhecidas))
    if not any(vetor):
        print("Nenhuma palavra conhecida: o vetor é só de zeros e não serve para buscar.")
    print(como_texto(vetor))
