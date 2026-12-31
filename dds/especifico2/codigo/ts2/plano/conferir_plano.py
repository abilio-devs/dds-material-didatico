"""Procura buracos no plano de teste. Uso: python conferir_plano.py [pasta]"""
import json
import sys
from pathlib import Path


def risco(item):
    """Probabilidade vezes impacto, os dois de 1 a 3."""
    return 0   # TODO: escreva aqui


def esquecidos(requisitos, plano):
    """Os requisitos que não estão nem em `itens` nem em `fora`, na ordem do documento."""
    return []   # TODO: escreva aqui


def sem_missao(plano):
    """Os itens que nenhuma missão cobre, do maior risco para o menor."""
    return []   # TODO: escreva aqui


def estouradas(plano):
    """Para cada equipe que passou do tempo, os minutos a mais. A previsão é multiplicada pelo fator."""
    return {}   # TODO: escreva aqui


def problemas(requisitos, plano):
    """Uma frase para cada buraco."""
    lista = [f"{codigo}: ninguém decidiu se entra ou fica de fora" for codigo in esquecidos(requisitos, plano)]
    lista += [f"{codigo}: entrou no plano, e nenhuma missão olha" for codigo in sem_missao(plano)]
    lista += [f"{equipe}: passou {minutos:.0f} min do tempo" for equipe, minutos in estouradas(plano).items()]
    lista += [f"{linha['requisito']}: ficou de fora sem motivo" for linha in plano["fora"] if not linha["motivo"].strip()]
    lista += [f"{m['id']}: a equipe {m['equipe']} não existe" for m in plano["missoes"] if m["equipe"] not in plano["equipes"]]
    if not any(letra.isdigit() for frase in plano["saida"] for letra in frase):
        lista.append("saida: nenhum critério tem número")
    return lista


def main():
    pasta = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    requisitos = json.loads((pasta / "requisitos.json").read_text(encoding="utf-8"))
    plano = json.loads((pasta / "plano.json").read_text(encoding="utf-8"))
    print("Do maior risco para o menor:")
    for item in sorted(plano["itens"], key=risco, reverse=True):
        print(f"  {risco(item)}  {item['requisito']:<6} {requisitos.get(item['requisito'], '?')}: {item['porque']}")
    achados = problemas(requisitos, plano)
    print("\n" + ("\n".join("BURACO  " + frase for frase in achados) or "OK: nenhum buraco no plano"))
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
