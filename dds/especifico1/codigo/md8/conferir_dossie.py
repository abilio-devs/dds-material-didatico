"""Confere se as partes de um dossiê existem e se nenhuma desmente a outra."""
import ast
import json
import re
import sys
from pathlib import Path

NOMES = {"metodo": "método", "tela": "tela", "mensagem": "mensagem"}


def ler_partes(dossie, pasta):
    """Devolve o texto de cada parte e a lista das que faltam."""
    textos, faltas = {}, []
    for nome, parte in dossie["partes"].items():
        caminho = pasta / parte["arquivo"]
        if caminho.exists():
            textos[nome] = caminho.read_text(encoding="utf-8")
        else:
            faltas.append(f"PARTE: {nome}: não achei {parte['arquivo']}")
    return textos, faltas


def fala(texto, trecho):
    """True se o trecho aparece inteiro: 72 não vale dentro de 172."""
    return re.search(rf"(?<!\w){re.escape(trecho)}(?!\w)", texto) is not None


def conferir_limites(limites, textos):
    """Cada número precisa aparecer onde foi prometido, e o valor antigo em lugar nenhum."""
    problemas = []
    for limite in limites:
        for nome in limite["onde"]:
            if nome in textos and not any(fala(textos[nome], t) for t in limite["escrito"]):
                problemas.append(f"LIMITE: {limite['regra']}: {nome} não diz "
                                 f"{' nem '.join(limite['escrito'])}")
        for nome, texto in textos.items():
            problemas += [f"LIMITE: {limite['regra']}: {nome} ainda diz {velho}"
                          for velho in limite.get("antes", []) if fala(texto, velho)]
    return problemas


def metodos(codigo):
    """Os métodos de um programa em Python, como Chamado.assumir."""
    return {f"{classe.name}.{item.name}" for classe in ast.parse(codigo).body
            if isinstance(classe, ast.ClassDef)
            for item in classe.body if isinstance(item, ast.FunctionDef)}


def existentes(textos):
    """O que cada parte tem para oferecer ao rastro."""
    achados = {}
    if "classes" in textos:
        achados["metodo"] = metodos(textos["classes"])
    if "telas" in textos:
        achados["tela"] = {tela["id"] for tela in json.loads(textos["telas"])["telas"]}
    if "mensagens" in textos:
        achados["mensagem"] = set(json.loads(textos["mensagens"]))
    return achados


def conferir_rastro(rastro, textos):
    """Regra, requisito, caso de uso, método, tela e mensagem precisam se encontrar."""
    regras = [r["id"] for r in json.loads(textos.get("regras", "[]"))]
    requisitos = json.loads(textos.get("requisitos", "[]"))
    casos = json.loads(textos.get("casos", '{"casos": []}'))["casos"]
    citadas = {origem for r in requisitos for origem in r["origem"]}
    com_caso = {codigo for caso in casos for codigo in caso["requisitos"]}
    funcionais = [r["id"] for r in requisitos if r["categoria"] == "funcional"]
    problemas = [f"RASTRO: {codigo}: nenhum requisito vem desta regra"
                 for codigo in regras if codigo not in citadas]
    achados = existentes(textos)
    for codigo in funcionais:
        if codigo not in com_caso:
            problemas.append(f"RASTRO: {codigo}: nenhum caso de uso atende")
        linha = rastro.get(codigo)
        if linha is None:
            problemas.append(f"RASTRO: {codigo}: falta a linha no rastro")
            continue
        for coluna, nomes in achados.items():
            valor = linha.get(coluna)
            if valor and valor not in nomes:
                problemas.append(f"RASTRO: {codigo}: {NOMES[coluna]} '{valor}' não existe")
            elif not valor and not linha.get("falta"):
                problemas.append(f"RASTRO: {codigo}: sem {NOMES[coluna]}, e ninguém disse por quê")
    problemas += [f"RASTRO: {codigo}: está no rastro, mas não é requisito"
                  for codigo in rastro if codigo not in funcionais]
    return problemas


def conferir_dados(dados):
    """Todo dado pessoal precisa de motivo, de leitores e de um fim."""
    perguntas = {"para_que": "para quê?", "quem_ve": "quem vê?", "ate_quando": "até quando?"}
    return [f"DADOS: {dado['dado']}: {pergunta}" for dado in dados
            for campo, pergunta in perguntas.items() if not dado.get(campo)]


def conferir(dossie, pasta):
    """Devolve todos os problemas, na ordem das quatro perguntas."""
    textos, problemas = ler_partes(dossie, pasta)
    problemas += conferir_limites(dossie["limites"], textos)
    problemas += conferir_rastro(dossie["rastro"], textos)
    return problemas + conferir_dados(dossie["dados"])


def main(arquivo="dossie.json"):
    """Mostra os problemas do dossiê ou diz que está tudo de acordo."""
    caminho = Path(arquivo)
    dossie = json.loads(caminho.read_text(encoding="utf-8"))
    problemas = conferir(dossie, caminho.parent)
    print("\n".join(problemas) if problemas else "OK: nenhuma parte desmente a outra")
    print(f"{len(dossie['partes'])} partes, {len(dossie['limites'])} limites, "
          f"{len(dossie['rastro'])} linhas de rastro, {len(dossie['dados'])} dados pessoais")


if __name__ == "__main__":
    main(*sys.argv[1:2])
