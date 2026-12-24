"""Passo 7: o mesmo find do mongosh, agora em Python (pymongo). Rode: python exemplo_pymongo.py"""
from datetime import datetime

from conectar_mongo import conectar_mongo

cliente, banco = conectar_mongo()
chamados = banco.chamados

print(chamados.count_documents({"status": "aberto"}))
for c in chamados.find({"status": "aberto", "nivel_prioridade": "alta"},
                       {"numero": 1, "sala": 1, "_id": 0}).sort("numero", 1):
    print(c)
dezembro = {"data_abertura": {"$gte": datetime(2026, 12, 1), "$lt": datetime(2027, 1, 1)}}
print(chamados.count_documents(dezembro))
chamado = chamados.find_one({"numero": 4})
print(type(chamado).__name__, chamado["tecnicos"][1]["nome"], chamado["data_abertura"])
cliente.close()
