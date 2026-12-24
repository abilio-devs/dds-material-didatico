"""Lista de prática do BD10: as suas respostas, em Python (o mesmo dicionário do LP10).

Troque cada None pela sua resposta e rode:  python conferir_mongo.py   (ou --so 6)
Teste antes no mongosh do Compass: a escrita é quase a mesma. Diferenças do Python:
  - a chave vai entre aspas: {"status": "aberto"}, e não {status: "aberto"};
  - True e False com maiúscula; data com datetime(2026, 11, 1) em vez de ISODate("2026-11-01");
  - a ordem do sort é uma lista de pares: [("numero", 1)] em vez de { numero: 1 }.

Formatos (veja o exemplo EX0, que não vale nota):
  contar  -> {"filtro": {...}}
  buscar  -> {"filtro": {...}, "projecao": {...}, "ordem": [("campo", 1)], "limite": 5}
             (projecao, ordem e limite só quando o exercício pedir)
  alterar -> uma lista de operações: [("update_one", filtro, mudanca), ...]
             (vale insert_one, insert_many, update_one, update_many, delete_one, delete_many)
  agregar -> o pipeline: [{"$match": ...}, {"$group": ...}, ...]
  validador -> o conteúdo do $jsonSchema: {"bsonType": "object", "required": [...], ...}
"""
from datetime import datetime  # noqa: F401  (você vai precisar no 5 e no 10)

# Exemplo: os chamados abertos da sala 204, só o número, pelo número.
EX0 = {"filtro": {"status": "aberto", "sala": "204"},
       "projecao": {"numero": 1, "_id": 0},
       "ordem": [("numero", 1)]}

# ---------- Aquecimento ----------

# 1. (contar) Quantos chamados têm prioridade baixa?
EX1 = None

# 2. (buscar) Os chamados da Biblioteca: numero, descricao e status, sem _id, pelo número.
EX2 = None

# 3. (contar) Quantos chamados de rede já estão fechados?
EX3 = None

# 4. (buscar) Os chamados em atendimento de prioridade alta OU média ($in):
#    numero e nivel_prioridade, sem _id, pelo número.
EX4 = None

# ---------- Prática ----------

# 5. (contar) Quantos chamados foram abertos em novembro de 2026?
EX5 = None

# 6. (buscar) Os chamados com MAIS de 5 máquinas paradas (detalhes_tecnicos.maquinas_afetadas):
#    numero e as máquinas, sem _id, da maior quantidade para a menor; no empate, pelo número.
EX6 = None

# 7. (contar) Em quantos chamados o Henrique Alves (T-039) está na lista de técnicos?
EX7 = None

# 8. (buscar) Os 5 chamados mais antigos que ainda NÃO fecharam: numero e descricao, sem _id.
EX8 = None

# 9. (contar) Quantos chamados estão sem categoria OU sem nenhum técnico?
#    Dica: {"tecnicos": {"$size": 0}} acha a lista vazia.
EX9 = None

# 10. (alterar) O Henrique pegou o chamado 79. Numa operação só (update_one):
#     status "em atendimento", categoria "software", e entram nas listas
#     o técnico  {"matricula_tecnico": "T-039", "nome": "Henrique Alves",
#                 "data_atendimento": datetime(2026, 12, 21)}
#     e o andamento {"sequencia": 1, "data_hora": datetime(2026, 12, 21, 9, 0),
#                    "texto": "Python 3.13 instalado em 10 dos 20 computadores"}
EX10 = None

# 11. (alterar) Todos os chamados de prioridade baixa que NÃO estão fechados passam
#     para a prioridade média (uma operação só).
EX11 = None

# ---------- Desafiando ----------

# 12. (agregar) As salas com 10 chamados ou mais: _id (a sala) e total,
#     da que tem mais para a que tem menos; no empate, pelo nome da sala.
EX12 = None

# 13. (agregar) Dos chamados fechados, por prioridade: _id (a prioridade), fechados
#     (quantos) e horas (a média de horas até o fechamento, com 1 casa: $round),
#     da maior média para a menor.
EX13 = None

# 14. (validador) O $jsonSchema da coleção tecnicos: matricula, nome e email obrigatórios;
#     matricula é texto no formato T-000 (pattern "^T-[0-9]{3}$"); nome é texto com pelo
#     menos 3 letras; email é texto com um @ no meio (pattern "^[^@ ]+@[^@ ]+$").
EX14 = None

# 15 é Python: complete lista/consultas_mongo.py e rode  pytest lista
