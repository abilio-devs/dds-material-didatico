"""Confere o que dá para medir nas páginas de uma pasta.

Uso: python conferir_pagina.py PASTA
Se a pasta tem um pedido.json, confere também o que o cliente pediu.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SEM_FIM = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
CAMPOS = {"input", "select", "textarea"}


class Pagina(HTMLParser):
    """Lê o HTML e guarda os elementos, na ordem, com o texto de cada um."""

    def __init__(self, texto):
        super().__init__()
        self.elementos, self.abertos, self.problemas = [], [], []
        self.tem_doctype = False
        self.feed(texto)
        for aberto in self.abertos:
            self.problemas.append(f"linha {aberto['linha']}: <{aberto['nome']}> abriu e não fechou")

    def handle_decl(self, decl):
        self.tem_doctype = decl.lower() == "doctype html"

    def handle_starttag(self, nome, atributos):
        novo = {"nome": nome, "atributos": {a: v or "" for a, v in atributos}, "texto": "",
                "linha": self.getpos()[0], "dentro": [e["nome"] for e in self.abertos]}
        self.elementos.append(novo)
        if nome not in SEM_FIM:
            self.abertos.append(novo)

    def handle_endtag(self, nome):
        if not self.abertos or self.abertos[-1]["nome"] != nome:
            esperado = f"</{self.abertos[-1]['nome']}>" if self.abertos else "nada"
            self.problemas.append(f"linha {self.getpos()[0]}: veio </{nome}>, e faltava {esperado}")
            if any(e["nome"] == nome for e in self.abertos):
                while self.abertos.pop()["nome"] != nome:
                    pass
            return
        self.abertos.pop()

    def handle_data(self, texto):
        for aberto in self.abertos:
            aberto["texto"] += texto

    def todos(self, *nomes):
        return [e for e in self.elementos if e["nome"] in nomes]


def nome_do_campo(campo, pagina):
    """O texto que diz o que é o campo: o label dele ou o aria-label."""
    for rotulo in pagina.todos("label"):
        if rotulo["atributos"].get("for") == campo["atributos"].get("id", "sem id"):
            return rotulo["texto"].strip()
    return campo["atributos"].get("aria-label", "").strip()


def conferir_html(caminho):
    pagina = Pagina(caminho.read_text(encoding="utf-8"))
    falta = pagina.problemas
    if not pagina.tem_doctype:
        falta.append("a primeira linha precisa ser <!DOCTYPE html>")
    if not any(e["atributos"].get("lang", "").startswith("pt") for e in pagina.todos("html")):
        falta.append('diga a língua da página: <html lang="pt-BR">')
    if not any(e["atributos"].get("name") == "viewport" for e in pagina.todos("meta")):
        falta.append("sem o meta viewport, o celular mostra a página encolhida")
    if not any("charset" in e["atributos"] for e in pagina.todos("meta")):
        falta.append('sem o meta charset="utf-8", os acentos podem quebrar')
    titulos = [e["texto"].strip() for e in pagina.todos("title") if "svg" not in e["dentro"]]
    if not titulos or not titulos[0]:
        falta.append("falta o <title>, que aparece na aba")
    for nome in ("h1", "main"):
        if len(pagina.todos(nome)) != 1:
            falta.append(f"a página precisa de um <{nome}>, e só um: há {len(pagina.todos(nome))}")
    anterior = 0
    for titulo in pagina.todos("h1", "h2", "h3", "h4", "h5", "h6"):
        nivel = int(titulo["nome"][1])
        if anterior and nivel > anterior + 1:
            falta.append(f"linha {titulo['linha']}: pulou de <h{anterior}> para <h{nivel}>")
        anterior = nivel
    ids = [e["atributos"]["id"] for e in pagina.elementos if "id" in e["atributos"]]
    for repetido in sorted({i for i in ids if ids.count(i) > 1}):
        falta.append(f'o id "{repetido}" aparece mais de uma vez')
    for campo in pagina.todos(*CAMPOS):
        if campo["atributos"].get("type") in ("hidden", "submit", "button"):
            continue
        if not nome_do_campo(campo, pagina):
            falta.append(f"linha {campo['linha']}: <{campo['nome']}> sem <label> ligado a ele")
        if "form" in campo["dentro"] and not campo["atributos"].get("name"):
            falta.append(f"linha {campo['linha']}: <{campo['nome']}> sem name não é enviado")
    for imagem in pagina.todos("img"):
        if "alt" not in imagem["atributos"]:
            falta.append(f"linha {imagem['linha']}: <img> sem alt")
    for item in pagina.todos("a", "button"):
        if not item["texto"].strip() and not item["atributos"].get("aria-label"):
            falta.append(f"linha {item['linha']}: <{item['nome']}> sem texto")
        if item["texto"].strip().lower() in ("clique aqui", "aqui", "ok", "saiba mais"):
            falta.append(f"linha {item['linha']}: “{item['texto'].strip()}” não diz para onde vai nem o que faz")
    for elemento, atributo in (("a", "href"), ("link", "href"), ("img", "src"), ("form", "action")):
        for item in pagina.todos(elemento):
            alvo = item["atributos"].get(atributo, "").split("#")[0].split("?")[0]
            if alvo and not re.match(r"[a-z]+:|//", alvo) and not (caminho.parent / alvo).exists():
                falta.append(f"linha {item['linha']}: {atributo} aponta para {alvo}, que não existe")
    return pagina, falta


def luz(cor):
    partes = [int(cor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in partes]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(uma, outra):
    claro, escuro = sorted((luz(uma), luz(outra)), reverse=True)
    return (claro + 0.05) / (escuro + 0.05)


def cor_de(valor, variaveis):
    """A cor em #rrggbb, ou None se não for uma cor simples."""
    achada = re.search(r"var\((--[\w-]+)\)", valor)
    if achada:
        valor = variaveis.get(achada.group(1), "")
    achada = re.search(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", valor)
    if not achada:
        return None
    cor = achada.group(1)
    return "#" + (cor if len(cor) == 6 else "".join(c * 2 for c in cor))


def conferir_css(caminho, paginas):
    texto = re.sub(r"/\*.*?\*/", "", caminho.read_text(encoding="utf-8"), flags=re.S)
    falta = []
    if texto.count("{") != texto.count("}"):
        falta.append(f"há {texto.count('{')} chaves abertas e {texto.count('}')} fechadas")
    raiz = re.search(r":root\s*\{([^}]*)\}", texto)
    variaveis = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;]+)", raiz.group(1))) if raiz else {}
    for usada in sorted(set(re.findall(r"var\((--[\w-]+)", texto)) - set(re.findall(r"(--[\w-]+)\s*:", texto))):
        falta.append(f"a variável {usada} é usada e não foi criada")
    for seletor, corpo in re.findall(r"([^{}]+)\{([^{}]*)\}", texto):
        seletor = " ".join(seletor.split())
        regras = {n.strip(): v.strip() for n, _, v in (r.partition(":") for r in corpo.split(";")) if v}
        if regras.get("outline") in ("none", "0") and "box-shadow" not in regras:
            falta.append(f"{seletor}: tirou o outline, e quem usa o teclado se perde")
        frente, fundo = cor_de(regras.get("color", ""), variaveis), cor_de(regras.get("background", regras.get("background-color", "")), variaveis)
        if frente and fundo and contraste(frente, fundo) < 4.5:
            falta.append(f"{seletor}: contraste de {int(contraste(frente, fundo) * 10) / 10}; o mínimo é 4.5")
    no_css = set(re.findall(r"\.([a-zA-Z][\w-]*)", re.sub(r"\{[^{}]*\}", "{}", texto)))
    no_html = {c for p in paginas for e in p.elementos for c in e["atributos"].get("class", "").split()}
    for classe in sorted(no_html - no_css):
        falta.append(f"a classe {classe} está no HTML e não está no CSS")
    return falta


def conferir_pedido(caminho, paginas):
    """Cada item do pedido diz um elemento, os atributos que ele tem e quantos são."""
    falta = []
    for item in json.loads(caminho.read_text(encoding="utf-8")):
        def serve(e):
            return (e["nome"] == item["elemento"] and item.get("dentro", "") in ("", *e["dentro"])
                    and all(k in e["atributos"] and v in ("", e["atributos"][k]) for k, v in item.get("atributos", {}).items()))
        quantos = sum(serve(e) for p in paginas for e in p.elementos)
        if quantos < item.get("minimo", 1):
            falta.append(f"{item['diga']} (<{item['elemento']}>: há {quantos}, mínimo {item.get('minimo', 1)})")
    return falta


def main(pasta):
    arquivos = sorted(pasta.glob("*.html"))
    if not arquivos:
        print(f"não há nenhum .html em {pasta}")
        return 1
    total, paginas = 0, []
    resultados = []
    for arquivo in arquivos:
        pagina, falta = conferir_html(arquivo)
        paginas.append(pagina)
        resultados.append((arquivo.name, falta))
    resultados += [(a.name, conferir_css(a, paginas)) for a in sorted(pasta.glob("*.css"))]
    if (pasta / "pedido.json").exists():
        resultados.append(("pedido", conferir_pedido(pasta / "pedido.json", paginas)))
    for nome, falta in resultados:
        print(f"{nome}: " + ("ok" if not falta else f"{len(falta)} a resolver"))
        for problema in falta:
            print(f"  FALTA: {problema}")
        total += len(falta)
    print("OK: passou no que dá para medir" if total == 0 else f"{total} a resolver")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("uso: python conferir_pagina.py PASTA")
        sys.exit(1)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(Path(sys.argv[1])))
