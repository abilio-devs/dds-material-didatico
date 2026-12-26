"""Decide se uma conversa passa. Vale a primeira regra que serve; sem regra, não passa."""
import csv


def ler(caminho):
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def serve(regra, origem, destino, porta):
    """A regra fala desta conversa? 'qualquer' serve para tudo. A porta chega como número."""
    return False


def decide(regras, origem, destino, porta):
    """Devolve 'permite' ou 'nega'."""
    return "permite"
