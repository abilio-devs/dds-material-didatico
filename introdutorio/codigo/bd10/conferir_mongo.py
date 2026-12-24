"""Confere as respostas da Lista de prática do BD10 no MongoDB, sem mostrar o gabarito.

Rode (na pasta do capítulo, com o .env do Passo 7):
  python conferir_mongo.py                       confere o respostas_mongo.py inteiro
  python conferir_mongo.py --so 6                confere só o exercício 6
  python conferir_mongo.py --respostas casa_mongo.py --esperado esperado_casa.json

Como funciona: o conferidor cria um banco de RASCUNHO (o nome do seu banco com
"_conferir" no fim), carrega nele a base de exemplo da pasta dados/ (os 80 chamados e
os 8 técnicos do livro), roda a sua resposta e compara o resultado com a assinatura
guardada no esperado_mongo.json (um hash: dá para saber se bateu, mas não dá para
ler a resposta). Cada exercício começa da base limpa. No fim, o rascunho é apagado:
o seu banco helpdesk_... não é tocado.
"""
import argparse
import hashlib
import importlib.util
import json
import random
import sys
from pathlib import Path

from bson import ObjectId, json_util
from pymongo.errors import PyMongoError

PASTA = Path(__file__).parent
OPERACOES = {"insert_one", "insert_many", "update_one", "update_many",
             "delete_one", "delete_many"}


def canonico(valor):
    """Texto único para um resultado: chaves em ordem alfabética, datas como $date."""
    return json_util.dumps(valor, sort_keys=True, ensure_ascii=False,
                           json_options=json_util.RELAXED_JSON_OPTIONS)


def assinatura(valor):
    return hashlib.sha256(canonico(valor).encode("utf-8")).hexdigest()[:16]


def sem_id(documentos):
    """Tira o _id gerado pelo banco (cada importação gera ObjectIds diferentes).

    O _id que não é ObjectId fica: no $group, ele é a chave do grupo.
    """
    return [{k: v for k, v in d.items() if not (k == "_id" and isinstance(v, ObjectId))}
            for d in documentos]


def ler_json_estendido(caminho):
    return json_util.loads(Path(caminho).read_text(encoding="utf-8"))


def carregar_base(banco, base):
    """Apaga e recarrega as coleções da base (nome -> arquivo .json da pasta dados/)."""
    for colecao, arquivo in base.items():
        documentos = ler_json_estendido(PASTA / arquivo)
        # Embaralhados de propósito (sempre do mesmo jeito): sem sort, a ordem não é garantida,
        # como no Atlas. Quem esquece o sort descobre aqui, e não na prova.
        random.Random(10).shuffle(documentos)
        banco[colecao].drop()
        banco[colecao].insert_many(documentos)


def todos_ordenados(colecao):
    """A coleção inteira, sem _id, numa ordem fixa (pelo número, ou pelo código)."""
    documentos = sem_id(colecao.find())
    return sorted(documentos, key=canonico)


def rodar(banco, tipo, nome_colecao, resposta):
    """Roda uma resposta e devolve o resultado (o que vai para a assinatura)."""
    colecao = banco[nome_colecao]
    if tipo == "contar":
        return colecao.count_documents(resposta["filtro"])
    if tipo == "buscar":
        cursor = colecao.find(resposta.get("filtro", {}), resposta.get("projecao"))
        if resposta.get("ordem"):
            cursor = cursor.sort(list(resposta["ordem"]))
        if resposta.get("limite"):
            cursor = cursor.limit(resposta["limite"])
        documentos = list(cursor)
        if any(isinstance(d.get("_id"), ObjectId) for d in documentos):
            raise ValueError('apareceu o _id no resultado: ponha "_id": 0 na projeção')
        return sem_id(documentos)
    if tipo == "agregar":
        return sem_id(colecao.aggregate(list(resposta)))
    if tipo == "alterar":
        for operacao in resposta:
            nome, *argumentos = operacao
            if nome not in OPERACOES:
                raise ValueError(f"operação {nome!r} não existe; use uma de {sorted(OPERACOES)}")
            getattr(colecao, nome)(*argumentos)
        return todos_ordenados(colecao)
    raise ValueError(f"tipo de exercício desconhecido: {tipo}")


def conferir_validador(banco, esperado, esquema):
    """Cria uma coleção com o validador do aluno e tenta gravar cada caso de teste."""
    banco.drop_collection("validacao")
    banco.create_collection("validacao", validator={"$jsonSchema": esquema})
    problemas = []
    for i, caso in enumerate(esperado["casos"], start=1):
        documento = json_util.loads(json.dumps(caso["documento"]))
        try:
            banco.validacao.insert_one(documento)
            aceitou = True
        except PyMongoError:
            aceitou = False
        if aceitou != (caso["deve"] == "aceitar"):
            verbo = "aceitou" if aceitou else "recusou"
            problemas.append(f"caso {i} ({caso['motivo']}): o validador {verbo}, "
                             f"e devia {caso['deve']}: {json.dumps(caso['documento'], ensure_ascii=False)}")
    banco.drop_collection("validacao")
    return problemas


def conferir_um(banco, base, numero, esperado, resposta):
    """Devolve (certo, mensagem) para um exercício."""
    carregar_base(banco, base)
    try:
        if esperado["tipo"] == "validador":
            problemas = conferir_validador(banco, esperado, resposta)
            if problemas:
                return False, "\n      ".join(problemas)
            return True, f"os {len(esperado['casos'])} casos passaram"
        resultado = rodar(banco, esperado["tipo"], esperado["colecao"], resposta)
    except (PyMongoError, ValueError, TypeError, KeyError) as erro:
        return False, f"ERRO: {erro}"
    if assinatura(resultado) == esperado["assinatura"]:
        return True, "certo"
    return False, dica(banco, esperado, resultado)


def dica(banco, esperado, resultado):
    """Uma pista do que está diferente, sem contar a resposta."""
    tipo = esperado["tipo"]
    if tipo == "contar":
        return f"deu {resultado}, e não é esse o número. Confira o filtro (nomes de campo e valores)."
    if tipo in ("buscar", "agregar"):
        if len(resultado) != esperado["quantos"]:
            return f"voltaram {len(resultado)} documento(s), e o esperado é {esperado['quantos']}."
        if assinatura(sorted(resultado, key=canonico)) == esperado.get("sem_ordem"):
            return "os documentos são os certos, mas a ORDEM não é a pedida (confira o sort)."
        return ("a quantidade bate, mas o conteúdo não: confira a projeção "
                "(só os campos pedidos, sem _id) e os nomes dos campos.")
    if tipo == "alterar":
        foco = esperado.get("foco")
        if foco:
            nome = f"o documento com {foco['campo']} = {foco['valor']}"
            documento = [d for d in resultado if d.get(foco["campo"]) == foco["valor"]]
            if not documento or assinatura(documento[0]) != foco["assinatura"]:
                return (f"{nome} não ficou como o pedido "
                        "(confira o $set, o $push, o $inc e os valores, inclusive as datas).")
            return f"{nome} está certo, mas você mudou outros documentos também."
        return "a coleção não ficou como a pedida: confira o filtro (quantos documentos mudaram?)."
    return "não bateu."


def carregar_respostas(caminho):
    especificacao = importlib.util.spec_from_file_location("respostas_aluno", caminho)
    modulo = importlib.util.module_from_spec(especificacao)
    especificacao.loader.exec_module(modulo)
    return modulo


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--respostas", default=PASTA / "respostas_mongo.py")
    parser.add_argument("--esperado", default=PASTA / "esperado_mongo.json")
    parser.add_argument("--so", type=int, help="confere só este exercício")
    args = parser.parse_args(argv)

    esperado = json.loads(Path(args.esperado).read_text(encoding="utf-8"))
    respostas = carregar_respostas(args.respostas)
    from conectar_mongo import conectar_mongo
    cliente, banco_aluno = conectar_mongo()
    rascunho = cliente[banco_aluno.name + "_conferir"]
    certos = conferidos = 0
    try:
        for numero, exercicio in esperado["exercicios"].items():
            if args.so and int(numero) != args.so:
                continue
            conferidos += 1
            resposta = getattr(respostas, f"EX{numero}", None)
            if resposta is None:
                print(f"Exercício {numero}: sem resposta (EX{numero} = None)")
                continue
            certo, mensagem = conferir_um(rascunho, esperado["base"], numero, exercicio, resposta)
            certos += certo
            print(f"Exercício {numero}: {'OK' if certo else 'ainda não'} · {mensagem}")
    finally:
        cliente.drop_database(rascunho.name)
        cliente.close()
    print(f"\n{certos} de {conferidos} certos.")
    return 0 if certos == conferidos else 1


if __name__ == "__main__":
    sys.exit(main())
