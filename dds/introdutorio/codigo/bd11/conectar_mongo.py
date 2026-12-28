"""Conecta no MongoDB (Atlas) usando a string guardada no .env (nunca no código).

Rode: python conectar_mongo.py
O .env é o mesmo do BD4 ao BD9, com duas linhas novas (veja o .env.exemplo):
MONGODB_URI=mongodb+srv://aluno:SENHA@cluster0.xxxxx.mongodb.net/
MONGODB_BANCO=helpdesk
"""
import re
import sys

from pymongo import MongoClient
from pymongo.errors import InvalidURI, OperationFailure, ServerSelectionTimeoutError

from conectar import PASTA, ler_env


def esconder_senha(uri):
    """Troca a senha da string por ****. Vai até o ÚLTIMO @: protege até a senha com @ sem %40."""
    return re.sub(r"(://[^:/]+:).*@", r"\1****@", uri)


def ler_config(caminho=PASTA / ".env"):
    """Devolve (uri, nome_do_banco) lidos do .env, ou sai com uma mensagem clara."""
    try:
        valores = ler_env(caminho)
    except FileNotFoundError:
        sys.exit("Não achei o .env. Copie o .env.exemplo para .env e cole a string do Atlas.")
    if "MONGODB_URI" not in valores:
        sys.exit("O .env não tem a linha MONGODB_URI=...")
    return valores["MONGODB_URI"], valores.get("MONGODB_BANCO", "helpdesk")


def conectar_mongo(caminho=PASTA / ".env"):
    """Abre o cliente do MongoDB e devolve (cliente, banco).

    O MongoClient não conecta na hora: a primeira operação é que conecta. Por isso o
    ping logo aqui, para o erro (senha, Network Access) aparecer já na conexão.
    """
    uri, nome_banco = ler_config(caminho)
    try:
        cliente = MongoClient(uri, serverSelectionTimeoutMS=15000)
        cliente.admin.command("ping")
    except InvalidURI as erro:
        sys.exit(f"String de conexão inválida. A senha tem @, :, / ou %? Troque por %40, %3A, "
                 f"%2F ou %25.\n({erro})")
    except OperationFailure as erro:
        sys.exit(f"O servidor respondeu, mas recusou o usuário ou a senha.\n({erro.details['errmsg']})")
    except ServerSelectionTimeoutError:
        sys.exit("Não consegui chegar no servidor em 15 s. Confira o Network Access do Atlas "
                 "(o seu IP atual está liberado?) e se a rede deixa passar a porta 27017.")
    return cliente, cliente[nome_banco]


if __name__ == "__main__":
    uri, nome = ler_config()
    print("Conectando em", esconder_senha(uri))
    cliente, banco = conectar_mongo()
    with cliente:
        versao = cliente.server_info()["version"]
        print(f"Banco: {banco.name} | MongoDB {versao}")
        for colecao in sorted(banco.list_collection_names()):
            print(f"  {colecao}: {banco[colecao].count_documents({})} documento(s)")
