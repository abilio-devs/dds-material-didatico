"""Gera o dossie.md, a porta de entrada para quem nunca viu o projeto."""
import json
import sys
from pathlib import Path

from conferir_dossie import conferir
from conferir_plano import ordenar


def tabela(titulos, linhas):
    """Monta uma tabela em Markdown."""
    partes = [titulos, ["---"] * len(titulos), *linhas]
    return "\n".join("| " + " | ".join(parte) + " |" for parte in partes)


def montar(dossie, tarefas, problemas):
    """Devolve o texto do dossiê. As partes continuam nos arquivos delas."""
    ordem, _ = ordenar(tarefas)
    situacao = f"**Atenção: {len(problemas)} pontos ainda não combinam.**" if problemas else \
        "As partes foram conferidas e combinam entre si."
    partes = [
        f"# Dossiê: {dossie['sistema']}",
        f"Versão {dossie['versao']}, de {dossie['data']}. {situacao}",
        dossie["resumo"],
        "## Por onde começar",
        tabela(["Se a pergunta é", "Abra", "Versão"],
               [[p["responde"], f"[{nome}]({p['arquivo']})", p["versao"]]
                for nome, p in dossie["partes"].items()]),
        "## Números que mandam",
        tabela(["Regra", "O que limita", "Valor"],
               [[x["regra"], x["nome"], x["escrito"][0]] for x in dossie["limites"]]),
        "## Rastro dos requisitos",
        tabela(["Requisito", "Método", "Tela", "Mensagem", "O que falta"],
               [[codigo, *(linha.get(c) or "-" for c in ("metodo", "tela", "mensagem", "falta"))]
                for codigo, linha in dossie["rastro"].items()]),
        "## Dados pessoais",
        tabela(["Dado", "Para quê", "Quem vê", "Até quando"],
               [[d["dado"], d["para_que"], ", ".join(d["quem_ve"]), d["ate_quando"]]
                for d in dossie["dados"]]),
        "## Plano",
        tabela(["Ordem", "Tarefa", "Requisitos", "Depende de", "Pronta quando"],
               [[str(n), f"{t['id']} {t['nome']}", ", ".join(t["requisitos"]) or "-",
                 ", ".join(t["depende"]) or "-", t["pronto"]] for n, t in enumerate(ordem, 1)]),
        "## Dúvidas em aberto",
        "\n".join(f"- {duvida}" for duvida in dossie["duvidas"]) or "Nenhuma.",
    ]
    return "\n\n".join(partes) + "\n"


def main(pasta="."):
    """Lê dossie.json e plano.json da pasta e grava o dossie.md nela."""
    pasta = Path(pasta)
    dossie, tarefas = (json.loads((pasta / nome).read_text(encoding="utf-8"))
                       for nome in ("dossie.json", "plano.json"))
    problemas = conferir(dossie, pasta)
    (pasta / "dossie.md").write_text(montar(dossie, tarefas, problemas), encoding="utf-8")
    print(f"dossie.md gravado, versão {dossie['versao']}, {len(problemas)} problemas")


if __name__ == "__main__":
    main(*sys.argv[1:2])
