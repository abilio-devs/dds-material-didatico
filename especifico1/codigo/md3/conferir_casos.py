"""Confere os casos de uso e se todo requisito funcional tem lugar no diagrama."""
import json
import re
import sys

TIPOS = ["pessoa", "sistema", "tempo"]


def ler(caminho):
    """Lê um arquivo JSON."""
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def quem_inclui(codigo, casos):
    """Devolve os ids dos casos que incluem o caso indicado."""
    return [caso["id"] for caso in casos if codigo in caso.get("inclui", [])]


def conferir_atores(modelo):
    """Confere os atores: tipo conhecido e pelo menos um caso de uso."""
    problemas = []
    usados = {nome for caso in modelo["casos"] for nome in caso.get("atores", [])}
    nomes = [ator["nome"] for ator in modelo["atores"]]
    for ator in modelo["atores"]:
        if ator.get("tipo") not in TIPOS:
            problemas.append(f"{ator['nome']}: o tipo deve ser pessoa, sistema ou tempo")
        if ator["nome"] not in usados:
            problemas.append(f"{ator['nome']}: ator sem nenhum caso de uso")
    problemas += [f"{nome}: aparece num caso, mas não está nos atores"
                  for nome in sorted(usados - set(nomes))]
    return problemas


def conferir_descricao(caso):
    """Confere se cada fluxo alternativo sai de um passo que existe."""
    descricao = caso.get("descricao")
    if not descricao:
        return []
    total = len(descricao["principal"])
    problemas = [f"a descrição não tem '{campo}'" for campo in ("antes", "depois")
                 if not descricao.get(campo)]
    if not descricao.get("alternativos"):
        problemas.append("a descrição não tem nenhum fluxo alternativo")
    for fluxo in descricao.get("alternativos", []):
        if not 1 <= fluxo["no_passo"] <= total:
            problemas.append(f"alternativo sai do passo {fluxo['no_passo']}, "
                             f"mas só há {total} passos")
    return problemas


def conferir_caso(caso, casos, codigos_rf):
    """Devolve os problemas de um caso de uso."""
    problemas = []
    ids = [outro["id"] for outro in casos]
    if not re.match(r"\w+[aeiou]r\b", caso["nome"].lower()):
        problemas.append("o nome deve começar com verbo: Abrir, Assumir, Reabrir")
    estende = caso.get("estende")
    if not caso.get("atores") and not estende and not quem_inclui(caso["id"], casos):
        problemas.append("ninguém usa: falta ator, include ou extend")
    if estende and not estende.get("condicao"):
        problemas.append("o extend precisa de uma condição")
    ligados = caso.get("inclui", []) + ([estende["caso"]] if estende else [])
    for alvo in ligados:
        if alvo not in ids or alvo == caso["id"]:
            problemas.append(f"ligação com '{alvo}', que não serve")
    for codigo in caso.get("requisitos", []):
        if codigo not in codigos_rf:
            problemas.append(f"o requisito {codigo} não é um funcional da lista")
    if not caso.get("requisitos"):
        problemas.append("não cita nenhum requisito funcional")
    return problemas + conferir_descricao(caso)


def conferir(modelo, requisitos):
    """Devolve todos os problemas do modelo."""
    funcionais = [r["id"] for r in requisitos if r["categoria"] == "funcional"]
    problemas = conferir_atores(modelo)
    for caso in modelo["casos"]:
        problemas += [f"{caso['id']}: {p}"
                      for p in conferir_caso(caso, modelo["casos"], funcionais)]
    citados = {rf for caso in modelo["casos"] for rf in caso.get("requisitos", [])}
    problemas += [f"{rf}: nenhum caso de uso atende este requisito"
                  for rf in funcionais if rf not in citados]
    return problemas


def main(caminho="casos.json", caminho_requisitos="../md2/requisitos.json"):
    """Mostra os problemas e os números para conferir no desenho."""
    modelo = ler(caminho)
    problemas = conferir(modelo, ler(caminho_requisitos))
    for problema in problemas:
        print("FALTA:", problema)
    if not problemas:
        print("OK: todos os requisitos funcionais têm caso de uso")
    casos = modelo["casos"]
    print(f"atores: {len(modelo['atores'])}, casos: {len(casos)}, "
          f"linhas: {sum(len(c.get('atores', [])) for c in casos)}, "
          f"include: {sum(len(c.get('inclui', [])) for c in casos)}, "
          f"extend: {sum(bool(c.get('estende')) for c in casos)}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
