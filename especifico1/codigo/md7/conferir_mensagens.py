"""Confere mensagens com o combinado em mensagens.json."""
import json
import sys
from datetime import datetime
from pathlib import Path

TIPOS = {"texto": str, "inteiro": int, "número": (int, float), "sim ou não": bool,
         "data e hora": str}


def tipo_certo(valor, tipo):
    """True se o valor é do tipo combinado."""
    if isinstance(valor, bool) and tipo != "sim ou não":
        return False
    return isinstance(valor, TIPOS[tipo])


def tem_fuso(texto):
    """True para data e hora com fuso, como 2027-05-10T14:03:00-03:00."""
    try:
        return datetime.fromisoformat(texto).tzinfo is not None
    except ValueError:
        return False


def conferir_campo(campo, valor):
    """Devolve o problema do valor, ou None."""
    nome, tipo = campo["nome"], campo["tipo"]
    if not tipo_certo(valor, tipo):
        return f"{nome}: esperava {tipo}"
    if tipo == "data e hora" and not tem_fuso(valor):
        return f"{nome}: falta o fuso, como em 2027-05-10T14:03:00-03:00"
    if "opcoes" in campo and valor not in campo["opcoes"]:
        return f"{nome}: use um destes: {', '.join(campo['opcoes'])}"
    medida = len(valor) if isinstance(valor, str) else valor
    if "minimo" in campo and medida < campo["minimo"]:
        return f"{nome}: abaixo de {campo['minimo']}"
    if "maximo" in campo and medida > campo["maximo"]:
        return f"{nome}: acima de {campo['maximo']}"
    return None


def conferir(combinado, conteudo):
    """Devolve todos os problemas de uma mensagem."""
    campos = {campo["nome"]: campo for campo in combinado["campos"]}
    problemas = [f"{nome}: não está no combinado" for nome in conteudo if nome not in campos]
    for nome, campo in campos.items():
        if nome in conteudo:
            problema = conferir_campo(campo, conteudo[nome])
            if problema:
                problemas.append(problema)
        elif campo["obrigatorio"]:
            problemas.append(f"{nome}: falta")
    return problemas


def main(arquivo="mensagens.json", exemplos="exemplos.json"):
    """Cada exemplo diz em que campo está o problema dele. Vazio: a mensagem é boa."""
    mensagens, casos = (json.loads(Path(a).read_text(encoding="utf-8"))
                        for a in (arquivo, exemplos))
    certos = 0
    for caso in casos:
        combinado = mensagens.get(caso["mensagem"], {"campos": []})
        problemas = conferir(combinado, caso["conteudo"])
        achados = [problema.split(":")[0] for problema in problemas]
        certo = achados == ([caso["problema"]] if caso["problema"] else [])
        certos += certo
        print("certo " if certo else "ERRADO", "-", caso["caso"],
              f"({'; '.join(problemas) or 'aceita'})")
    print(f"{certos} de {len(casos)} exemplos como o esperado")


if __name__ == "__main__":
    main(*sys.argv[1:3])
