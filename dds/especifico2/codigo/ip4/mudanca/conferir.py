"""Compara a foto da casa velha com a da nova. Uso: python conferir.py velha.json nova.json combinado.json"""
import hashlib
import json
import sys

CAMPOS = ["sala", "problema", "prioridade", "aberto_em", "situacao", "tecnico"]


def digital(chamado):
    """O resumo de um chamado: 12 letras que mudam se qualquer campo mudar. A ordem dos campos não importa."""
    raise NotImplementedError("escreva no Passo 7")


def diferencas(antigo, novo):
    """Os nomes dos campos que mudaram, na ordem de CAMPOS."""
    raise NotImplementedError("escreva no Passo 7")


def balanco(velha, nova, combinado):
    """Uma frase para cada surpresa. Lista vazia quer dizer que tudo o que mudou estava combinado.

    combinado = {"ficam": [13], "mudam": {"11": ["situacao"]}}"""
    raise NotImplementedError("escreva no Passo 7")


def ler(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        return json.load(arquivo)


def main():
    velha, nova, combinado = (ler(caminho) for caminho in sys.argv[1:4])
    velhos, novos = velha["chamados"], nova["chamados"]
    print(f"{len(velhos)} na velha = {len(novos)} na nova + {len(combinado['ficam'])} que ficam")
    print("resumo da velha:", hashlib.sha256("".join(digital(c) for c in velhos).encode()).hexdigest()[:12])
    surpresas = balanco(velhos, novos, combinado)
    print("\n".join(surpresas) if surpresas else "Nenhuma surpresa")
    return 1 if surpresas else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
