"""Junta abertura.md, regras, requisitos e casos de uso no documento.md."""
import sys

from conferir_casos import ler


def tabela(titulos, linhas):
    """Monta uma tabela em Markdown."""
    partes = [titulos, ["---"] * len(titulos), *linhas]
    return "\n".join("| " + " | ".join(parte) + " |" for parte in partes)


def parte_requisito(req):
    """Um requisito com a origem, a prioridade e os critérios."""
    criterios = "\n".join(f"- {criterio}" for criterio in req["criterios"])
    return (f"### {req['id']} {req['titulo']}\n\n{req['texto']}\n\n"
            f"Origem: {', '.join(req['origem'])}. Prioridade: {req['prioridade']}.\n\n{criterios}")


def parte_descricao(caso):
    """A descrição de um caso de uso, com os passos numerados."""
    d = caso["descricao"]
    linhas = [f"### {caso['id']} {caso['nome']}", "", f"**Antes:** {d['antes']}", ""]
    linhas += [f"{n}. {passo}" for n, passo in enumerate(d["principal"], 1)]
    for fluxo in d["alternativos"]:
        inicio = f"**No passo {fluxo['no_passo']}, se {fluxo['condicao']}:**"
        linhas += ["", f"{inicio} {fluxo['resultado']}"]
    return "\n".join([*linhas, "", f"**Depois:** {d['depois']}"])


def montar(abertura, versoes, regras, requisitos, modelo):
    """Devolve o texto completo do documento de requisitos."""
    casos = modelo["casos"]
    atual = versoes[-1]
    funcionais = [r for r in requisitos if r["categoria"] == "funcional"]
    outros = [r for r in requisitos if r["categoria"] != "funcional"]
    partes = [
        f"# Documento de requisitos: {modelo['sistema']}",
        f"Versão {atual['versao']}, de {atual['data']}. Situação: {atual['situacao']}.",
        "## Histórico de versões",
        tabela(["Versão", "Data", "O que mudou", "Situação"],
               [[v["versao"], v["data"], v["mudou"], v["situacao"]] for v in versoes]),
        abertura.strip(),
        "## Regras de negócio",
        tabela(["Código", "Regra"], [[r["id"], r["regra"]] for r in regras]),
        "## Casos de uso", "![Diagrama de casos de uso](casos-de-uso.png)",
        tabela(["Código", "Caso de uso", "Atores", "Requisitos"],
               [[c["id"], c["nome"], ", ".join(c.get("atores", [])) or "(por outro caso)",
                 ", ".join(c["requisitos"])] for c in casos]),
        *[parte_descricao(c) for c in casos if c.get("descricao")],
        "## Requisitos funcionais", *[parte_requisito(r) for r in funcionais],
        "## Requisitos não funcionais", *[parte_requisito(r) for r in outros],
    ]
    return "\n\n".join(partes) + "\n"


def main(pasta_md1="../md1", pasta_md2="../md2"):
    """Lê as partes e grava o documento.md."""
    with open("abertura.md", encoding="utf-8") as arquivo:
        abertura = arquivo.read()
    versoes = ler("versoes.json")
    texto = montar(abertura, versoes, ler(f"{pasta_md1}/regras.json"),
                   ler(f"{pasta_md2}/requisitos.json"), ler("casos.json"))
    with open("documento.md", "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)
    print(f"documento.md gravado, versão {versoes[-1]['versao']}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
