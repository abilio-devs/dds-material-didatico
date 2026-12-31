"""Mede se um manual é fácil de seguir. Uso: python leitura.py manual.md"""
import re
import sys

# Palavras que só a equipe entende, e o que dizer no lugar.
JARGAO = {"login": "entrar", "credenciais": "usuário e senha", "backend": "sistema", "frontend": "tela", "payload": "",
          "endpoint": "endereço", "token": "", "browser": "navegador", "registro": "chamado", "interface": "tela",
          "funcionalidade": "o que dá para fazer", "funcionalidades": "o que dá para fazer"}


def frases(texto):
    """As frases do texto, sem o número do passo. Uma frase acaba em ponto, exclamação, interrogação ou fim de linha."""
    raise NotImplementedError("escreva no Passo 4")


def longas(texto, limite=20):
    """As frases com mais de `limite` palavras."""
    raise NotImplementedError("escreva no Passo 4")


def dificeis(texto):
    """As palavras do JARGAO que aparecem no texto, em ordem alfabética, sem repetir. Maiúscula não importa."""
    raise NotImplementedError("escreva no Passo 4")


def sem_imagem_descrita(texto):
    """Quantas imagens não têm descrição entre os colchetes."""
    return len(re.findall(r"!\[\s*\]\(", texto))


def limpar(texto):
    """Tira do Markdown o que não se lê em voz alta: títulos, tabelas, imagens e negrito."""
    linhas = [linha for linha in texto.splitlines() if not re.match(r"\s*(#|\||!\[)", linha)]
    return "\n".join(linhas).replace("**", "").replace("`", "")


def main():
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        inteiro = arquivo.read()
    texto = limpar(inteiro)
    todas = frases(texto)
    palavras = sum(len(f.split()) for f in todas)
    print(f"{palavras} palavras em {len(todas)} frases")
    achados = [f"frase longa ({len(f.split())} palavras): {f[:60]}..." for f in longas(texto)]
    achados += [f"palavra da equipe: {p}" + (f" (tente: {JARGAO[p]})" if JARGAO[p] else "") for p in dificeis(texto)]
    if sem_imagem_descrita(inteiro):
        achados.append(f"imagens sem descrição: {sem_imagem_descrita(inteiro)}")
    print("\n".join(achados) if achados else "Nada a apontar. Agora, teste com uma pessoa.")
    return 1 if achados else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
