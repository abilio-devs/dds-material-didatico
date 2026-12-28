"""Lista de prática do BD11, exercícios 9 a 12 (MongoDB): as suas respostas, em Python.

Troque cada None pela sua resposta e rode:
  python conferir_mongo.py --respostas respostas_estacao_mongo.py --esperado esperado_estacao_mongo.json
(ou acrescente --so 10). O formato é o do BD10: teste antes no mongosh e lembre das
três diferenças (chave entre aspas, datetime no lugar de ISODate, ordem como lista de pares).
A base do conferidor são as coleções leituras e leituras_minuto do livro (dados/).

  contar  -> {"filtro": {...}}
  buscar  -> {"filtro": {...}, "projecao": {...}, "ordem": [("campo", 1)]}
  agregar -> o pipeline: [{"$match": ...}, {"$group": ...}, ...]
"""
from datetime import datetime  # noqa: F401  (você vai precisar no 10)

# Exemplo: as leituras com alerta da sessão de 7/12, só t_s e temp_c, por t_s.
EX0 = {"filtro": {"codigo_sessao": "2026-12-07-lab2", "alerta": True},
       "projecao": {"t_s": 1, "temp_c": 1, "_id": 0},
       "ordem": [("t_s", 1)]}

# 9. (contar, coleção leituras) Na sessão 2026-12-11-lab2, quantas leituras têm alerta
#    com o ventilador DESLIGADO?
EX9 = None

# 10. (buscar, coleção leituras) As leituras da sessão 2026-12-17-lab2 das 14h29 em diante:
#     t_s e temp_c, sem _id, por t_s.
EX10 = None

# 11. (agregar, coleção leituras) Por sessão: _id (o código), umidade (a média, com $round
#     de 1 casa) e maxima (a maior temperatura), pelo código.
EX11 = None

# 12. (agregar, coleção leituras_minuto) Por sessão que teve alerta: _id (o código),
#     minutos (quantos baldes têm pelo menos 1 alerta) e alertas (o total), do maior total
#     para o menor.
EX12 = None
