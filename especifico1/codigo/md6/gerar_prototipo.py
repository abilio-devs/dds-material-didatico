"""Lê o telas.json e grava um protótipo que clica, em HTML, para testar com pessoas."""
import json
import sys
from html import escape
from pathlib import Path

ESTILO = """*{box-sizing:border-box}
body{margin:0;background:#D7DCE5;font-family:system-ui,sans-serif;font-size:%(letra)spx;color:%(texto)s}
main{max-width:26rem;min-height:100vh;margin:auto;padding:1.25rem;background:%(fundo)s}
h1{font-size:1.5em;margin:.2em 0 1em}
label,legend{display:block;font-weight:600;margin:1em 0 .3em;padding:0}
fieldset{border:0;margin:1.4em 0 0;padding:0}
input[type=text]{width:100%%;font:inherit;padding:.6em;border:2px solid %(texto)s;border-radius:.4em}
.opcao{display:flex;align-items:center;gap:.6em;font-weight:400;margin:.4em 0;min-height:24px}
input[type=radio]{width:24px;height:24px;margin:0}
.ajuda{color:%(texto_fraco)s;margin:.2em 0 .7em}
.erro{color:%(erro)s;font-weight:600;margin:.3em 0}
button{font:inherit;font-weight:600;min-height:%(botao_altura)spx;padding:0 1em;border-radius:.4em;
border:2px solid %(botao)s;cursor:pointer}
.acao{display:block;width:100%%;margin-top:1em;background:%(botao)s;color:%(texto_botao)s}
/* o primeiro botão da tela é o principal; os outros ficam só com a borda */
.acao~.acao{background:%(fundo)s;color:%(texto)s}
.chamado{display:block;width:100%%;margin-top:.8em;padding:.8em;text-align:left;background:%(fundo)s;
color:%(texto)s;border-left:.6em solid var(--cor)}
.chamado span{display:block;font-weight:400}
:focus-visible{outline:4px solid %(texto)s;outline-offset:1px}"""

ROTEIRO = """const telas=[...document.querySelectorAll('section')];
function abrir(id){
  const nova=telas.find(t=>t.id===id);
  if(!nova){document.getElementById('recado').textContent='Esta tela ainda não foi desenhada.';return}
  document.getElementById('recado').textContent='';
  telas.forEach(t=>{t.hidden=t!==nova});
  document.title=nova.querySelector('h1').textContent;
  nova.querySelector('h1').focus();
}
function conferir(tela){
  let primeiro=null;
  tela.querySelectorAll('[data-erro]').forEach(grupo=>{
    const campo=grupo.querySelector('input');
    const vazio=campo.type==='radio'?!grupo.querySelector(':checked'):!campo.value.trim();
    grupo.querySelector('.erro').textContent=vazio?grupo.dataset.erro:'';
    campo.setAttribute('aria-invalid',vazio);
    if(vazio&&!primeiro)primeiro=campo;
  });
  if(primeiro)primeiro.focus();
  return !primeiro;
}
document.querySelectorAll('[data-erro]').forEach(grupo=>grupo.addEventListener('input',e=>{
  grupo.querySelector('.erro').textContent='';
  e.target.setAttribute('aria-invalid',false);
}));
document.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{
  if(b.dataset.confere==='sim'&&!conferir(b.closest('section')))return;
  abrir(b.dataset.vai);
}));"""


def campo(item, codigo):
    """Um campo de texto, com rótulo, ajuda e lugar para a mensagem de erro."""
    ajuda = f'<p class="ajuda" id="{codigo}a">{escape(item.get("ajuda", ""))}</p>'
    return (f'<div data-erro="{escape(item.get("erro") or "Campo inválido")}">'
            f'<label for="{codigo}">{escape(item.get("rotulo", ""))}</label>{ajuda}'
            f'<input type="text" id="{codigo}" aria-describedby="{codigo}a {codigo}e">'
            f'<p class="erro" id="{codigo}e"></p></div>')


def escolha(item, codigo):
    """Uma pergunta com opções, em botões de rádio."""
    opcoes = "".join(f'<label class="opcao"><input type="radio" name="{codigo}" '
                     f'aria-describedby="{codigo}e">{escape(opcao)}</label>'
                     for opcao in item["opcoes"])
    return (f'<fieldset data-erro="{escape(item.get("erro") or "Campo inválido")}">'
            f'<legend>{escape(item.get("rotulo", ""))}</legend>{opcoes}'
            f'<p class="erro" id="{codigo}e"></p></fieldset>')


def desenhar(item, codigo):
    """Transforma um item do JSON num pedaço de HTML."""
    texto, vai = escape(item.get("texto", "")), escape(item.get("vai", ""))
    if item["tipo"] == "campo":
        return campo(item, codigo)
    if item["tipo"] == "escolha":
        return escolha(item, codigo)
    if item["tipo"] == "botao":
        confere = "sim" if item.get("confere") else "nao"
        return (f'<button type="button" class="acao" data-vai="{vai}" '
                f'data-confere="{confere}">{texto}</button>')
    if item["tipo"] == "chamado":
        situacao = escape(item.get("situacao", ""))
        return (f'<button type="button" class="chamado" style="--cor:{escape(item["cor"])}" '
                f'data-vai="{vai}">{texto}<span>{situacao}</span></button>')
    return f"<p>{texto}</p>"


def montar(projeto):
    """O HTML completo, com uma seção para cada tela."""
    estilo = ESTILO % {**projeto["cores"], **projeto["tamanhos"]}
    secoes = []
    for numero, tela in enumerate(projeto["telas"]):
        itens = "\n".join(desenhar(item, f"c{numero}_{n}") for n, item in enumerate(tela["itens"]))
        escondida = "" if tela["id"] == projeto["inicio"] else " hidden"
        secoes.append(f'<section id="{escape(tela["id"])}"{escondida}>'
                      f'<h1 tabindex="-1">{escape(tela["titulo"])}</h1>\n{itens}</section>')
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Protótipo</title><style>{estilo}</style></head><body><main>'
            f'{"".join(secoes)}<p id="recado" role="status"></p></main>'
            f"<script>{ROTEIRO}</script></body></html>")


def main(arquivo="telas.json"):
    """Grava o protótipo ao lado do JSON."""
    caminho = Path(arquivo)
    projeto = json.loads(caminho.read_text(encoding="utf-8"))
    saida = caminho.with_name("prototipo.html")
    saida.write_text(montar(projeto), encoding="utf-8")
    print(f"{saida.name} gravado: {len(projeto['telas'])} telas")


if __name__ == "__main__":
    main(*sys.argv[1:2])
