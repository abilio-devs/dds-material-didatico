"""Confere a forma dos requisitos e se toda regra de negócio virou requisito."""
import json
import re
import sys

CAMPOS = ["id", "titulo", "categoria", "texto", "origem", "prioridade", "criterios"]
CATEGORIAS = ["funcional", "desempenho", "segurança", "usabilidade",
              "confiabilidade", "compatibilidade", "manutenção"]
PARTES = ["dad[oa]s?", "quando", "então"]
PRIORIDADES = ["essencial", "importante", "desejável"]
VAGAS = ["rápido", "rápida", "rapidamente", "fácil", "facilmente", "simples",
         "intuitivo", "intuitiva", "moderno", "moderna", "seguro", "segura",
         "amigável", "adequado", "adequada", "quando possível", "etc"]


def ler(caminho):
    """Lê um arquivo JSON."""
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def palavras_vagas(texto):
    """Devolve as palavras da lista VAGAS que aparecem no texto."""
    return [vaga for vaga in VAGAS
            if re.search(rf"\b{re.escape(vaga)}\b", texto.lower())]


def conferir_um(req, codigos_das_regras):
    """Devolve os problemas de forma de um requisito."""
    faltando = [f"falta preencher '{campo}'" for campo in CAMPOS if not req.get(campo)]
    if faltando:
        return faltando
    problemas = []
    funcional = req["categoria"] == "funcional"
    if not re.fullmatch(r"RF\d{2}" if funcional else r"RNF\d{2}", req["id"]):
        problemas.append("o id deve ser RF01 (funcional) ou RNF01 (não funcional)")
    if req["categoria"] not in CATEGORIAS:
        problemas.append(f"categoria '{req['categoria']}' não existe")
    if req["prioridade"] not in PRIORIDADES:
        problemas.append(f"prioridade '{req['prioridade']}' não existe")
    for origem in req["origem"]:
        if origem.startswith("RN") and origem not in codigos_das_regras:
            problemas.append(f"a origem {origem} não está nas regras")
    for vaga in palavras_vagas(req["texto"] + " " + " ".join(req["criterios"])):
        problemas.append(f"'{vaga}' é vago; troque por algo que se mede")
    if funcional and len(req["criterios"]) < 2:
        problemas.append("escreva 2 critérios: um em que dá certo e um em que não dá")
    for numero, criterio in enumerate(req["criterios"], 1):
        minusculo = criterio.lower()
        if not all(re.search(rf"\b{p}\b", minusculo) for p in PARTES):
            problemas.append(f"critério {numero} sem Dado, quando, então")
        if not funcional and not re.search(r"\d", criterio):
            problemas.append(f"critério {numero} não tem número para medir")
    return problemas


def regras_sem_requisito(regras, requisitos):
    """Devolve os códigos das regras que nenhum requisito cita como origem."""
    citadas = {origem for req in requisitos for origem in req.get("origem", [])}
    return [regra["id"] for regra in regras if regra["id"] not in citadas]


def conferir(requisitos, regras):
    """Devolve todos os problemas, um texto para cada um."""
    codigos = [regra["id"] for regra in regras]
    problemas, vistos = [], set()
    for posicao, req in enumerate(requisitos, 1):
        nome = req.get("id") or f"requisito na posição {posicao}"
        problemas += [f"{nome}: {p}" for p in conferir_um(req, codigos)]
        if nome in vistos:
            problemas.append(f"{nome}: id repetido")
        vistos.add(nome)
    problemas += [f"{codigo}: nenhum requisito cita esta regra"
                  for codigo in regras_sem_requisito(regras, requisitos)]
    essenciais = sum(req.get("prioridade") == "essencial" for req in requisitos)
    if essenciais > 0.6 * len(requisitos):
        problemas.append(f"{essenciais} de {len(requisitos)} são essenciais; "
                         "se quase tudo é essencial, nada foi priorizado")
    return problemas


def main(caminho="requisitos.json", caminho_regras="../md1/regras.json"):
    """Mostra os problemas e o resumo."""
    requisitos, regras = ler(caminho), ler(caminho_regras)
    problemas = conferir(requisitos, regras)
    for problema in problemas:
        print("FALTA:", problema)
    if not problemas:
        print("OK: requisitos na forma certa e todas as regras cobertas")
    funcionais = sum(req.get("categoria") == "funcional" for req in requisitos)
    print(f"funcionais: {funcionais}, não funcionais: {len(requisitos) - funcionais}, "
          f"regras: {len(regras)}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
