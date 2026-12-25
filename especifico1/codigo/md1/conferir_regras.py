"""Confere a forma do regras.json. Quem confere o conteúdo é a pessoa entrevistada."""
import json
import re
import sys

CAMPOS = ["id", "nome", "tipo", "regra", "fonte", "cumpre", "quebra"]
TIPOS = ["restrição", "decisão", "cálculo", "ação"]
VAGAS = ["rápido", "rapidamente", "logo", "urgente", "geralmente", "normalmente",
         "às vezes", "quando possível", "adequado", "muito tempo", "etc"]


def palavras_vagas(texto):
    """Devolve as palavras da lista VAGAS que aparecem no texto."""
    return [vaga for vaga in VAGAS
            if re.search(rf"\b{re.escape(vaga)}\b", texto.lower())]


def conferir(regras):
    """Devolve a lista de problemas de forma encontrados nas regras."""
    problemas = []
    vistos = set()
    for posicao, regra in enumerate(regras, 1):
        codigo = regra.get("id") or f"regra na posição {posicao}"
        for campo in CAMPOS:
            if not str(regra.get(campo, "")).strip():
                problemas.append(f"{codigo}: falta preencher '{campo}'")
        if not re.fullmatch(r"RN\d{2}", regra.get("id", "")):
            problemas.append(f"{codigo}: o id deve ser RN e dois números, como RN03")
        if codigo in vistos:
            problemas.append(f"{codigo}: id repetido")
        vistos.add(codigo)
        if regra.get("tipo") and regra["tipo"] not in TIPOS:
            problemas.append(f"{codigo}: tipo '{regra['tipo']}' não existe")
        for vaga in palavras_vagas(regra.get("regra", "")):
            problemas.append(f"{codigo}: '{vaga}' é vago; troque por algo que se mede")
    return problemas


def main(caminho="regras.json"):
    """Lê o arquivo, mostra os problemas e o resumo por tipo."""
    with open(caminho, encoding="utf-8") as arquivo:
        regras = json.load(arquivo)
    problemas = conferir(regras)
    for problema in problemas:
        print("FALTA:", problema)
    if not problemas:
        print("OK: todas as regras têm a forma certa")
    resumo = ", ".join(
        f"{tipo}: {sum(r.get('tipo') == tipo for r in regras)}" for tipo in TIPOS)
    print(f"{len(regras)} regras ({resumo})")


if __name__ == "__main__":
    main(*sys.argv[1:2])
