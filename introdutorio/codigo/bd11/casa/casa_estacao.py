"""Para casa do BD11, Tarefa 2: um mini-ETL sem banco (roda no Pydroid 3 ou no computador).

O monitor_casa.txt é o texto da serial de uma sessão curta: 2026-12-20-lab3, que começou
às 08:00:00 de 20/12/2026. Complete as duas funções e rode:  pytest casa   (ou, no
Pydroid, rode o test_casa.py). Só a biblioteca padrão do Python: json e datetime.
"""
import json  # noqa: F401  (você vai precisar)
from datetime import datetime, timedelta  # noqa: F401

INICIO = datetime(2026, 12, 20, 8, 0, 0)


def ler(caminho, inicio=INICIO):
    """Lê o texto da serial e devolve a lista de leituras (dicionários), só as que são leitura
    (têm "temp_c"), cada uma com a chave nova "data_hora": o início mais t_s segundos,
    como TEXTO no formato "2026-12-20 08:00:05" (dica: str() de um datetime)."""
    raise NotImplementedError  # apague esta linha e escreva o seu código


def resumo_por_minuto(leituras):
    """Devolve um dicionário {"08:00": {"n": 12, "media": 27.9, "alertas": 7}, ...}:
    para cada minuto (o "HH:MM" da data_hora), quantas leituras, a temperatura média
    (round com 1 casa) e quantas tiveram alerta."""
    raise NotImplementedError  # apague esta linha e escreva o seu código
