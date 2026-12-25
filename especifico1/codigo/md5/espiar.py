"""Roda a cena.py, anota quem chamou quem no helpdesk.py e grava o sequencia.md."""
import sys
from pathlib import Path

import helpdesk
from cena import cena


class Espiao:
    """Guarda as mensagens trocadas entre os objetos."""

    def __init__(self):
        self.objetos = []     # todos os que apareceram, na ordem
        self.pilha = ["Tela"]
        self.linhas = []

    def nome(self, objeto):
        """Chamado1, Chamado2, Comentario1..."""
        if not any(objeto is outro for outro in self.objetos):
            self.objetos.append(objeto)
        iguais = [outro for outro in self.objetos if type(outro) is type(objeto)]
        posicao = next(n for n, outro in enumerate(iguais, 1) if outro is objeto)
        return f"{type(objeto).__name__}{posicao}"

    def interessa(self, quadro):
        """Só métodos públicos das classes do helpdesk, e a criação de objetos."""
        objeto, metodo = quadro.f_locals.get("self"), quadro.f_code.co_name
        if quadro.f_globals.get("__name__") != helpdesk.__name__ or objeto is None:
            return False
        if isinstance(getattr(type(objeto), metodo, None), property):
            return False
        return metodo == "__init__" or not metodo.startswith(("_", "<"))

    def __call__(self, quadro, acontecimento, valor):
        """O Python chama isto a cada início e fim de função."""
        if acontecimento not in ("call", "return") or not self.interessa(quadro):
            return
        metodo = quadro.f_code.co_name
        if acontecimento == "call":
            quem = self.nome(quadro.f_locals["self"])
            texto = "criar" if metodo == "__init__" else f"{metodo}()"
            self.linhas.append(f"{self.pilha[-1]}->>{quem}: {texto}")
            self.pilha.append(quem)
        else:
            quem = self.pilha.pop()
            if valor is not None:
                resposta = valor if isinstance(valor, (bool, int, str)) else "objeto"
                if type(valor).__module__ == helpdesk.__name__:
                    resposta = self.nome(valor)
                self.linhas.append(f"{quem}-->>{self.pilha[-1]}: {resposta}")


def main():
    """Observa a cena, mostra as mensagens e grava o desenho."""
    espiao = Espiao()
    sys.setprofile(espiao)
    try:
        cena()
    finally:
        sys.setprofile(None)
    print("\n".join(espiao.linhas))
    diagrama = "\n".join(["sequenceDiagram", *(f"    {linha}" for linha in espiao.linhas)])
    Path("sequencia.md").write_text(f"# Diagrama de sequência\n\n```mermaid\n{diagrama}\n```\n",
                                    encoding="utf-8")
    chamadas = sum("-->>" not in linha for linha in espiao.linhas)
    print(f"\nsequencia.md gravado: {chamadas} chamadas, "
          f"{len(espiao.linhas) - chamadas} respostas")


if __name__ == "__main__":
    main()
