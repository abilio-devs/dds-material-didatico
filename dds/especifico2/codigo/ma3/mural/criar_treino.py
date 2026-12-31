"""Cria a pasta treino, com um projeto pequeno e o histórico dele. Uso: python criar_treino.py
Tudo é inventado. Se a pasta já existir, o programa para sem mexer nela."""
import os
import subprocess
import sys
from pathlib import Path

PASTA = Path("treino")

PAGINAS_1 = '''"""As páginas do mural. Cada função devolve o texto de uma página."""
from html import escape

from prazo import vence


def moldura(titulo, miolo):
    return f"<!DOCTYPE html><html lang='pt-BR'><meta charset='utf-8'><title>{titulo}</title><body>{miolo}</body></html>"


def fila(chamados):
    linhas = "".join(f"<li><a href='/chamado/{c['numero']}'>{escape(c['problema'])}</a></li>" for c in chamados)
    return moldura("Fila", f"<h1>Fila</h1><ul>{linhas}</ul>")
'''

DETALHE = '''

def detalhe(chamado):
    problema = escape(chamado["problema"])
    return moldura(f"Chamado {chamado['numero']}", f"""
        <h1>Chamado {chamado['numero']}</h1>
        <p>{problema}</p>
        <p>Sala {escape(chamado['sala'])}. Resolver até {vence(chamado)}</p>""")
'''

BUSCA = '''

def busca(palavra, chamados):
    achados = [c for c in chamados if palavra.lower() in c["problema"].lower()]
    if not achados:
        return moldura("Busca", f"<h1>Busca</h1><p>Nada com {palavra}. Tente só o nome da sala.</p>")
    return fila(achados)
'''

DETALHE_NOVO = '''

def detalhe(chamado):
    problema = chamado["problema"]
    return moldura(f"Chamado {chamado['numero']}", f"""
        <h1>Chamado {chamado['numero']}</h1>
        <label>Problema <input readonly size="60" value="{problema}"></label>
        <p>Sala {escape(chamado['sala'])}. Resolver até {vence(chamado)}</p>""")
'''

PRAZO = '''"""Até quando cada chamado deve ser resolvido."""
from datetime import datetime, timedelta

HORAS = {"alta": 2, "média": 24, "baixa": 72}


def vence(chamado):
    aberto = datetime.fromisoformat(chamado["aberto_em"])
    return f"{aberto + timedelta(hours=HORAS[chamado['prioridade']]):%d/%m, %Hh%M}"
'''

DADOS = '''"""Chamados de exemplo, todos inventados."""
CHAMADOS = [
    {"numero": 1, "sala": "7", "problema": "Lâmpada queimada", "prioridade": "média", "aberto_em": "2027-10-18T07:40"},
    {"numero": 2, "sala": "3", "problema": "O teclado não escreve o ç", "prioridade": "baixa", "aberto_em": "2027-10-18T08:05"},
    {"numero": 3, "sala": "Lab 2", "problema": 'A tecla "Enter" do computador 9 afunda', "prioridade": "média", "aberto_em": "2027-10-18T09:12"},
]
'''

SERVIDOR = '''"""Liga o mural só neste computador. Uso: python servidor.py"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

import paginas
from dados import CHAMADOS


class Mural(BaseHTTPRequestHandler):
    def do_GET(self):
        endereco = urlparse(self.path)
        partes = endereco.path.strip("/").split("/")
        achado = [c for c in CHAMADOS if partes[0] == "chamado" and partes[-1] == str(c["numero"])]
        if achado:
            pagina = paginas.detalhe(achado[0])
        elif partes[0] == "busca" and hasattr(paginas, "busca"):
            pagina = paginas.busca(parse_qs(endereco.query).get("q", [""])[0], CHAMADOS)
        else:
            pagina = paginas.fila(CHAMADOS)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(pagina.encode("utf-8"))


if __name__ == "__main__":
    print("Abra http://127.0.0.1:8090 e pare com Ctrl + C")
    HTTPServer(("127.0.0.1", 8090), Mural).serve_forever()
'''

TESTES = '''import paginas
from dados import CHAMADOS


def test_a_fila_mostra_todos():
    assert paginas.fila(CHAMADOS).count("<li>") == 3


def test_a_pagina_diz_o_prazo():
    assert "Resolver até 19/10, 07h40" in paginas.detalhe(CHAMADOS[0])


def test_a_pagina_mostra_o_problema():
    assert "Lâmpada queimada" in paginas.detalhe(CHAMADOS[0])
'''

COMENTARIOS = '''

def comentarios(textos):
    """A lista de comentários de um chamado."""
    return "<ul>" + "".join(f"<li>{texto}</li>" for texto in textos) + "</ul>"
'''


def passos():
    """Cada passo: (frase do commit, {arquivo: conteúdo}, etiqueta)."""
    ate_busca = PAGINAS_1 + DETALHE + BUSCA
    cor = ate_busca.replace("<body>", "<body style='font-family:sans-serif;max-width:40em;margin:2em auto'>")
    contagem = cor.replace("<h1>Fila</h1>", "<h1>Fila, com {len(chamados)}</h1>")
    novo = contagem.replace(DETALHE, DETALHE_NOVO)
    volta = novo.replace("return moldura(f\"Chamado {chamado['numero']}\", f\"\"\"", "return moldura(f\"Chamado {chamado['numero']}\", f\"\"\"\n        <a href='/'>Voltar</a>")
    return [
        ("Começa o mural: a fila e a página do chamado", {"dados.py": DADOS, "prazo.py": PRAZO, "paginas.py": PAGINAS_1 + DETALHE, "servidor.py": SERVIDOR, "test_mural.py": TESTES}, "v1.0"),
        ("Escreve o LEIA-ME", {"LEIA-ME.md": "# Mural de chamados\n\nProjeto de treino.\n"}, None),
        ("Busca por uma palavra", {"paginas.py": ate_busca}, None),
        ("Letra mais fácil de ler", {"paginas.py": cor}, None),
        ("A fila diz quantos são", {"paginas.py": contagem}, None),
        ("O problema agora dá para copiar com um clique", {"paginas.py": novo}, None),
        ("Link para voltar à fila", {"paginas.py": volta}, None),
        ("Lista de comentários", {"paginas.py": volta + COMENTARIOS}, None),
        ("Explica como ligar", {"LEIA-ME.md": "# Mural de chamados\n\nProjeto de treino. Ligue com `python servidor.py`.\n"}, "v1.1"),
    ]


def git(*partes, quando=None):
    ambiente = dict(os.environ)
    if quando:
        ambiente.update(GIT_AUTHOR_DATE=quando, GIT_COMMITTER_DATE=quando)
    nome = ["-c", "user.name=Equipe do mural", "-c", "user.email=mural@exemplo.invalid", "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false"]
    subprocess.run(["git", *nome, *partes], cwd=PASTA, check=True, env=ambiente, capture_output=True)


def main():
    if PASTA.exists():
        print("A pasta treino já existe. Para recomeçar, mude o nome dela e rode de novo.")
        return 1
    PASTA.mkdir()
    git("init", "-b", "main")
    (PASTA / ".gitignore").write_text("__pycache__/\n.pytest_cache/\n", encoding="utf-8", newline="\n")
    for dia, (frase, arquivos, etiqueta) in enumerate(passos(), 1):
        for nome, conteudo in arquivos.items():
            (PASTA / nome).write_text(conteudo, encoding="utf-8", newline="\n")
        git("add", ".")
        git("commit", "-m", frase, quando=f"2027-10-{dia:02d}T10:00:00-03:00")
        if etiqueta:
            git("tag", etiqueta)
    print(f"Pronto: a pasta treino tem {len(passos())} commits, da v1.0 à v1.1.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
