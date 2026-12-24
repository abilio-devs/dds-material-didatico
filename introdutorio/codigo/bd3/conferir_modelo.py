"""Confere um modelo conceitual escrito em JSON e lê o modelo em voz alta.

Rode: python conferir_modelo.py modelo.json
Cada linha começa com OK, ATENÇÃO (vale olhar de novo) ou FALTA (está errado).
"""
import json
import re
import sys

NOME_VALIDO = re.compile(r"^[a-z][a-z0-9_]*$")  # minúsculas, sem acento, snake_case
CARDINALIDADES = {"1", "N"}


def carregar(caminho):
    """Lê o modelo do arquivo JSON (como no capítulo LP10)."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def conferir_nomes(modelo):
    """Todo nome de entidade, atributo e relacionamento em snake_case, sem acento."""
    nomes = list(modelo["entidades"])
    for dados in modelo["entidades"].values():
        nomes += dados["atributos"] + dados.get("multivalorados", [])
    for rel in modelo["relacionamentos"]:
        nomes += [rel["nome"]] + rel.get("atributos", [])
    ruins = [nome for nome in nomes if not NOME_VALIDO.match(nome)]
    if ruins:
        return ["FALTA: nomes fora do padrão (minúsculas, sem acento, _): "
                + ", ".join(ruins)]
    return ["OK: todos os nomes em minúsculas, sem acento e sem espaço"]


def conferir_entidades(modelo):
    """Identificador presente e nenhum atributo fazendo o papel de ligação."""
    mensagens = []
    entidades = modelo["entidades"]
    for nome, dados in entidades.items():
        ident = dados.get("identificador", [])
        if not ident:
            mensagens.append(f"FALTA: {nome} não tem identificador")
        elif not set(ident) <= set(dados["atributos"]):
            mensagens.append(f"FALTA: o identificador de {nome} "
                             "não está na lista de atributos")
        else:
            mensagens.append(f"OK: {nome} tem identificador: {' + '.join(ident)}")
        if len(dados["atributos"]) + len(dados.get("multivalorados", [])) < 2:
            mensagens.append(f"ATENÇÃO: {nome} tem um atributo só. "
                             "Não seria atributo de outra entidade?")
        for atributo in dados["atributos"]:
            for outra, dados_outra in entidades.items():
                if outra == nome:
                    continue
                ident_outra = dados_outra.get("identificador", [])
                chaves = ([outra, f"id_{outra}"] + ident_outra
                          + [f"{chave}_{outra}" for chave in ident_outra])  # matricula_tecnico
                if atributo in chaves:
                    mensagens.append(f"FALTA: o atributo {atributo} em {nome} aponta para "
                                     f"{outra}. No conceitual, a ligação é um "
                                     "relacionamento (losango), não um atributo")
    return mensagens


def conferir_relacionamentos(modelo):
    """Cada relacionamento liga duas entidades que existem, com cardinalidade nas duas pontas."""
    mensagens = []
    entidades = modelo["entidades"]
    for rel in modelo["relacionamentos"]:
        a, b = rel["liga"]
        card = rel.get("cardinalidade", [])
        if a not in entidades or b not in entidades:
            mensagens.append(f"FALTA: {rel['nome']} liga uma entidade que não existe: "
                             f"{a} ou {b}")
        elif len(card) != 2 or not set(card) <= CARDINALIDADES:
            mensagens.append(f"FALTA: {rel['nome']} precisa de cardinalidade "
                             "nas duas pontas, 1 ou N")
        else:
            mensagens.append(f"OK: {rel['nome']} liga {a} e {b} ({card[0]}:{card[1]})")
    ligadas = {nome for rel in modelo["relacionamentos"] for nome in rel["liga"]}
    for nome in entidades:
        if nome not in ligadas:
            mensagens.append(f"ATENÇÃO: {nome} não participa de nenhum relacionamento")
    return mensagens


def conferir_fracas(modelo):
    """Entidade fraca precisa de um relacionamento 1:N com a dona."""
    mensagens = []
    for nome, dados in modelo["entidades"].items():
        dona = dados.get("fraca_de")
        if not dona:
            continue
        certo = any(rel["liga"] == [dona, nome]
                    and rel.get("cardinalidade") == ["1", "N"]
                    for rel in modelo["relacionamentos"])
        if certo:
            mensagens.append(f"OK: {nome} é fraca e depende de {dona} (1:N)")
        else:
            mensagens.append(f"FALTA: {nome} é fraca, mas falta o relacionamento "
                             f"1:N com {dona}, nessa ordem")
    return mensagens


def resumo(modelo):
    """Conta entidades, relacionamentos por tipo e entidades fracas."""
    tipos = {"1:1": 0, "1:N": 0, "N:N": 0}
    for rel in modelo["relacionamentos"]:
        card = sorted(rel.get("cardinalidade", []))  # "1" vem antes de "N"
        chave = ":".join(card)
        if chave in tipos:
            tipos[chave] += 1
    fracas = sum(1 for dados in modelo["entidades"].values() if dados.get("fraca_de"))
    return (f"Resumo: {len(modelo['entidades'])} entidades, {len(modelo['relacionamentos'])} "
            f"relacionamentos (1:1: {tipos['1:1']}, 1:N: {tipos['1:N']}, N:N: {tipos['N:N']}), "
            f"{fracas} entidade(s) fraca(s)")


def ler_em_voz_alta(modelo):
    """Uma frase por relacionamento, nos dois sentidos."""
    quantos = {"1": "um só", "N": "vários"}
    frases = []
    for rel in modelo["relacionamentos"]:
        a, b = rel["liga"]
        card = rel.get("cardinalidade", [])
        if len(card) == 2 and set(card) <= CARDINALIDADES:
            frases.append(f"{rel['nome']}: cada {a} -> {quantos[card[1]]} {b}; "
                          f"cada {b} -> {quantos[card[0]]} {a}")
    return frases


def conferir(modelo):
    """Devolve todas as mensagens, na ordem em que o programa mostra."""
    return (conferir_nomes(modelo) + conferir_entidades(modelo)
            + conferir_relacionamentos(modelo) + conferir_fracas(modelo))


if __name__ == "__main__":
    caminho = sys.argv[1] if len(sys.argv) > 1 else "modelo.json"
    modelo = carregar(caminho)
    for mensagem in conferir(modelo):
        print(mensagem)
    print(resumo(modelo))
    print("Leia em voz alta:")
    for frase in ler_em_voz_alta(modelo):
        print("  " + frase)
