"""Gera o links.md: um link para cada requisito, que abre a Issue já preenchida."""
import sys
from urllib.parse import quote, urlencode

from conferir_requisitos import ler


def corpo(req):
    """Devolve o texto da Issue em Markdown."""
    criterios = "\n".join(f"- [ ] {criterio}" for criterio in req["criterios"])
    return (f"{req['texto']}\n\n**Origem:** {', '.join(req['origem'])}\n"
            f"**Prioridade:** {req['prioridade']}\n\n"
            f"### Critérios de aceite\n{criterios}\n")


def link(repositorio, req):
    """Devolve o endereço que abre a Issue pronta no GitHub."""
    rotulo = "funcional" if req["categoria"] == "funcional" else "não funcional"
    campos = {"title": f"{req['id']} {req['titulo']}", "body": corpo(req),
              "labels": f"{rotulo},{req['prioridade']}"}
    return f"https://github.com/{repositorio}/issues/new?" + urlencode(campos, quote_via=quote)


if __name__ == "__main__":
    if len(sys.argv) != 2 or "/" not in sys.argv[1]:
        sys.exit("Uso: python links_issues.py seu-usuario/helpdesk-modelagem")
    requisitos = ler("requisitos.json")
    linhas = [f"- [{req['id']} {req['titulo']}]({link(sys.argv[1], req)})"
              for req in requisitos]
    with open("links.md", "w", encoding="utf-8") as arquivo:
        arquivo.write("\n".join(linhas) + "\n")
    print(f"links.md gravado com {len(linhas)} links")
