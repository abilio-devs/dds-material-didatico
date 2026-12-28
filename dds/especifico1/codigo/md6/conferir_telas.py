"""Confere no telas.json o que dá para medir. O resto é com o teclado, o zoom e as pessoas."""
import json
import re
import sys
from pathlib import Path

CONTRASTE_MINIMO = 4.5   # WCAG 2.2, critério 1.4.3
ALVO_MINIMO = 24         # WCAG 2.2, critério 2.5.8
PARES = [("texto", "fundo"), ("texto_fraco", "fundo"), ("erro", "fundo"),
         ("texto_botao", "botao")]
BOTOES_VAGOS = ["ok", "sim", "não", "enviar", "confirmar", "clique aqui", "aqui"]


def luminancia(cor):
    """Quanto a cor #RRGGBB brilha, de 0 (preto) a 1 (branco), pela fórmula da WCAG."""
    canais = [int(cor[posicao:posicao + 2], 16) / 255 for posicao in (1, 3, 5)]
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(uma, outra):
    """A relação de contraste entre duas cores, de 1 (iguais) a 21 (preto e branco)."""
    clara, escura = sorted((luminancia(uma), luminancia(outra)), reverse=True)
    return (clara + 0.05) / (escura + 0.05)


def mostrar(valor):
    """Uma casa, sem arredondar para cima: 4,48 não passa e não pode aparecer como 4.5."""
    return f"{int(valor * 10) / 10}"


def conferir_aparencia(projeto):
    """Contraste das cores e altura do botão."""
    cores, problemas = projeto["cores"], []
    for frente, fundo in PARES:
        valor = contraste(cores[frente], cores[fundo])
        if valor < CONTRASTE_MINIMO:
            problemas.append(f"contraste de {frente} com {fundo} é {mostrar(valor)}; "
                             f"o mínimo é {CONTRASTE_MINIMO}")
    altura = projeto["tamanhos"]["botao_altura"]
    if altura < ALVO_MINIMO:
        problemas.append(f"botão com {altura} de altura; o mínimo é {ALVO_MINIMO}")
    return problemas


def conferir_item(item, nomes):
    """Problemas de um item de tela."""
    problemas = []
    if item["tipo"] in ("botao", "chamado") and item.get("vai") not in nomes:
        problemas.append(f"'{item['texto']}' leva a '{item.get('vai', '')}', que não existe")
    if item["tipo"] == "botao" and item["texto"].lower() in BOTOES_VAGOS:
        problemas.append(f"o botão '{item['texto']}' não diz o que acontece")
    if item["tipo"] == "chamado" and not item.get("situacao"):
        problemas.append(f"'{item['texto']}' mostra a situação só pela cor")
    if item["tipo"] in ("campo", "escolha"):
        nome = item.get("rotulo") or item.get("ajuda", "")
        if not item.get("rotulo"):
            problemas.append(f"o campo '{nome}' não tem rótulo")
        if not item.get("erro"):
            problemas.append(f"o campo '{nome}' não tem mensagem de erro")
        elif re.match(r"erro\b|campo inválido", item["erro"].lower()):
            problemas.append(f"a mensagem '{item['erro']}' não diz como corrigir")
    return problemas


def alcancadas(projeto):
    """As telas a que se chega tocando nos botões, a partir da inicial."""
    por_nome = {tela["id"]: tela for tela in projeto["telas"]}
    vistas = [projeto["inicio"]]
    for nome in vistas:
        for item in por_nome[nome]["itens"]:
            if item.get("vai") in por_nome and item["vai"] not in vistas:
                vistas.append(item["vai"])
    return vistas


def conferir(projeto):
    """Devolve todos os problemas encontrados."""
    nomes = [tela["id"] for tela in projeto["telas"]]
    problemas = conferir_aparencia(projeto)
    for tela in projeto["telas"]:
        problemas += [f"{tela['id']}: {p}" for item in tela["itens"]
                      for p in conferir_item(item, nomes)]
        if not any(item.get("vai") for item in tela["itens"]):
            problemas.append(f"{tela['id']}: não tem saída")
    chegam = alcancadas(projeto)
    return problemas + [f"{nome}: ninguém chega a esta tela" for nome in nomes
                        if nome not in chegam]


def main(arquivo="telas.json"):
    """Mostra os problemas e o contraste de cada par."""
    projeto = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    problemas = conferir(projeto)
    for problema in problemas:
        print("FALTA:", problema)
    print(f"{len(problemas)} problemas" if problemas else "OK: passou no que dá para medir")
    for frente, fundo in PARES:
        valor = contraste(projeto["cores"][frente], projeto["cores"][fundo])
        print(f"  {frente} com {fundo}: {mostrar(valor)}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
