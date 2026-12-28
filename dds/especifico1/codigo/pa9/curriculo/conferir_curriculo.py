"""Confere o que dá para medir num currículo. Uso: python conferir_curriculo.py

Ele não envia nada para lugar nenhum: só lê o curriculo.html desta pasta.
"""
import html
import re
import sys
from pathlib import Path

MAXIMO = 350   # palavras: mais do que isso dificilmente cabe em uma página
FORA = {
    "um CPF": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|\bCPF\b",
    "um RG": r"\bRG\b",
    "endereço completo": r"\b(Rua|Avenida|Av\.|Travessa)\s[^·]{3,50}\d|\bCEP\b|\b\d{5}-\d{3}\b",
    "idade, nascimento ou estado civil": r"\b\d+ anos de idade\b|\bnasci(do|da|mento)\b|\bsolteir[oa]\b|\bcasad[oa]\b",
}


def problemas(pagina):
    """Devolve a lista do que falta arrumar no texto da página."""
    achados = []
    if re.search(r"<img\b", pagina, re.I):
        achados.append("há uma imagem: o currículo não precisa de foto")
    pagina = re.sub(r"<!--.*?-->|<title>.*?</title>", " ", pagina, flags=re.S)
    texto = html.unescape(re.sub(r"<[^>]+>", " ", pagina))
    sobrou = re.findall(r"\[[^\]]*\]", texto)
    if sobrou:
        achados.append(f"ainda há {len(sobrou)} trechos do modelo, como {sobrou[0]}")
    for nome, padrao in FORA.items():
        if re.search(padrao, texto, re.I):
            achados.append(f"parece haver {nome}: tire")
    palavras = len(texto.split())
    if palavras > MAXIMO:
        achados.append(f"{palavras} palavras: corte até caber em uma página, com no máximo {MAXIMO}")
    return achados


if __name__ == "__main__":
    lista = problemas(Path(__file__).with_name("curriculo.html").read_text(encoding="utf-8"))
    for problema in lista:
        print("FALTA:", problema)
    print("OK: agora peça a alguém que leia" if not lista else f"{len(lista)} coisas para arrumar")
    sys.exit(bool(lista))
