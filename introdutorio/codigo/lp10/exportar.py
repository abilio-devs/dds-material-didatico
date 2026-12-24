# exportar.py - copia os chamados do CSV para um arquivo JSON
import csv
import json

with open("chamados.csv", "r", encoding="utf-8", newline="") as arquivo:
    fila = list(csv.DictReader(arquivo))

for chamado in fila:
    chamado["prazo"] = int(chamado["prazo"])

with open("chamados.json", "w", encoding="utf-8") as arquivo:
    json.dump(fila, arquivo, ensure_ascii=False, indent=2)

print(f"{len(fila)} chamado(s) exportado(s) para chamados.json")
