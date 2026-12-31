// Site dos livros. Sem bibliotecas e sem rastreamento: o que o aluno marca fica só no aparelho dele.
{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  // quem chega por um endereço antigo, com index.html no fim, passa a ver o endereço da pasta
  if (/\/index\.html$/.test(location.pathname) && location.protocol !== 'file:') {
    history.replaceState(null, '', location.pathname.slice(0, -10) + location.search + location.hash);
  }

  const livro = document.body.dataset.livro || '';
  const artigo = $('article[data-pagina]');
  const pagina = artigo ? artigo.dataset.pagina : '';

  // memória do aparelho (pode estar bloqueada: o site funciona sem ela)
  const ler = (chave, padrao) => {
    try { return JSON.parse(localStorage.getItem(`livros:${livro}:${chave}`)) ?? padrao; } catch { return padrao; }
  };
  const guardar = (chave, valor) => {
    try { localStorage.setItem(`livros:${livro}:${chave}`, JSON.stringify(valor)); } catch { /* sem memória */ }
  };

  // janelas
  const abrir = (id) => { const d = document.getElementById(id); if (d && !d.open) d.showModal(); return d; };
  $$('dialog').forEach((d) => {
    d.addEventListener('click', (ev) => {
      if (ev.target === d || ev.target.closest('.fechar') || ev.target.closest('a')) d.close();
    });
  });
  $('#abrir-sumario')?.addEventListener('click', () => {
    const d = abrir('sumario');
    if (!$('.indice', d)) $('[aria-current]', d)?.scrollIntoView({ block: 'center' });
  });

  // copiar código
  document.addEventListener('click', async (ev) => {
    const b = ev.target.closest('.copiar');
    if (!b) return;
    const texto = $('pre', b.closest('.code')).textContent;
    try {
      await navigator.clipboard.writeText(texto);
      b.textContent = 'Copiado';
    } catch {
      const s = getSelection();
      s.selectAllChildren($('pre', b.closest('.code')));
      b.textContent = 'Selecionado';
    }
    setTimeout(() => { b.textContent = 'Copiar'; }, 1800);
  });

  // ampliar figura
  document.addEventListener('click', (ev) => {
    const a = ev.target.closest('.ampliar');
    if (!a || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    ev.preventDefault();
    const img = new Image();
    img.src = $('img', a).src;
    img.alt = $('img', a).alt;
    $('#lupa .area').replaceChildren(img);
    abrir('lupa');
  });

  if (artigo) {
    guardar('ultima', { arquivo: location.pathname.split('/').pop() || '', titulo: $('h1').textContent, rotulo: $('.abre .cod').textContent });

    // checklist
    const feitos = ler(`checks:${pagina}`, {});
    $$('.checks li').forEach((li, i) => {
      const rotulo = document.createElement('label');
      const caixa = document.createElement('input');
      const texto = document.createElement('span');
      caixa.type = 'checkbox';
      caixa.checked = !!feitos[i];
      texto.append(...li.childNodes);
      rotulo.append(caixa, texto);
      li.append(rotulo);
      caixa.addEventListener('change', () => { feitos[i] = caixa.checked; guardar(`checks:${pagina}`, feitos); });
    });

    // alternativas: marca a escolha, sem dizer se está certa (a correção é em aula)
    const escolhas = ler(`alternativas:${pagina}`, {});
    $$('.alternativas').forEach((ul, q) => {
      const itens = $$(':scope > li', ul);
      ul.setAttribute('role', 'radiogroup');
      ul.setAttribute('aria-label', 'Alternativas');
      const mostrar = () => itens.forEach((li, i) => {
        li.setAttribute('aria-checked', String(escolhas[q] === i));
        li.tabIndex = escolhas[q] === i || (escolhas[q] == null && i === 0) ? 0 : -1;
      });
      const marcar = (i) => {
        escolhas[q] = escolhas[q] === i ? null : i;
        guardar(`alternativas:${pagina}`, escolhas);
        mostrar();
      };
      itens.forEach((li, i) => {
        li.setAttribute('role', 'radio');
        li.addEventListener('click', (ev) => { if (!ev.target.closest('a') && !String(getSelection())) marcar(i); });
        li.addEventListener('keydown', (ev) => {
          if (ev.key === ' ' || ev.key === 'Enter') { ev.preventDefault(); marcar(i); }
          const passo = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[ev.key];
          if (passo) { ev.preventDefault(); itens[(i + passo + itens.length) % itens.length].focus(); }
        });
      });
      mostrar();
    });

    // grade de autoavaliação: a coluna "Errei" vira caixa de marcar
    const erros = ler(`errei:${pagina}`, {});
    $$('table').forEach((t) => {
      if (t.rows[0]?.cells[1]?.textContent.trim() !== 'Errei') return;
      [...t.rows].slice(1).forEach((linha) => {
        const n = linha.cells[0].textContent.trim();
        const caixa = document.createElement('input');
        caixa.type = 'checkbox';
        caixa.setAttribute('aria-label', `Errei a questão ${n}`);
        caixa.checked = !!erros[n];
        caixa.addEventListener('change', () => { erros[n] = caixa.checked; guardar(`errei:${pagina}`, erros); });
        linha.cells[1].replaceChildren(caixa);
      });
    });

    // seção atual no índice lateral
    const links = new Map($$('.lateral a').map((a) => [a.hash.slice(1), a]));
    const titulos = $$('h2[id],h3[id]', artigo).filter((h) => links.has(h.id));
    let atual = null;
    const seguir = () => {
      let h = null;
      for (const t of titulos) { if (t.getBoundingClientRect().top < 140) h = t; else break; }
      const a = h && links.get(h.id);
      if (a === atual) return;
      atual?.removeAttribute('aria-current');
      a?.setAttribute('aria-current', 'true');
      atual = a;
      const lat = $('.lateral');
      if (a && lat.offsetParent) {
        const r = a.getBoundingClientRect(), l = lat.getBoundingClientRect();
        if (r.top < l.top + 40 || r.bottom > l.bottom - 40) lat.scrollTop += r.top - l.top - l.height / 2;
      }
    };
    let pedido = 0;
    addEventListener('scroll', () => { cancelAnimationFrame(pedido); pedido = requestAnimationFrame(seguir); }, { passive: true });
    seguir();
  }

  // continuar de onde parou
  const botao = $('#continuar');
  const ultima = botao && ler('ultima', null);
  if (ultima && /^[\w-]+\.html$/.test(ultima.arquivo)) {
    botao.href = ultima.arquivo;
    botao.textContent = `Continuar em ${/^[A-Z]{2}\d+$/.test(ultima.rotulo) ? ultima.rotulo : ultima.titulo}`;
  }

  // busca
  const campo = $('#q');
  if (campo) {
    let base = null;
    const saida = $('#resultados');
    const plano = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    const aviso = (t) => { const p = document.createElement('p'); p.textContent = t; saida.replaceChildren(p); };
    const carregar = async () => {
      if (base) return base;
      const r = await fetch('busca.json');
      if (!r.ok) throw new Error(r.status);
      base = (await r.json()).map(([arq, rot, tit, anc, txt]) => ({ arq, rot, tit, anc, txt, pt: plano(tit), px: plano(txt.normalize('NFC')) }));
      return base;
    };
    const trecho = (item, termos) => {
      const span = document.createElement('span');
      const frase = termos.join(' ');
      const alvo = item.px.includes(frase) ? frase : termos[0];
      const pos = Math.max(0, item.px.indexOf(alvo));
      const ini = Math.max(0, pos - 50);
      const parte = item.txt.slice(ini, pos + 110);
      const pp = plano(parte);
      const i = pp.length === parte.length ? pp.indexOf(alvo) : -1;
      if (ini) span.append('…');
      if (i >= 0) {
        const m = document.createElement('mark');
        m.textContent = parte.slice(i, i + alvo.length);
        span.append(parte.slice(0, i), m, parte.slice(i + alvo.length));
      } else span.append(parte);
      if (pos + 110 < item.txt.length) span.append('…');
      return span;
    };
    let vez = 0;
    const buscar = async () => {
      const minha = ++vez;
      const termos = plano(campo.value).split(/\s+/).filter((t) => t.length > 1);
      if (!termos.length) { saida.replaceChildren(); return; }
      let itens;
      try { itens = await carregar(); } catch { aviso('A busca precisa de internet na primeira vez. Confira a conexão e tente de novo.'); return; }
      if (minha !== vez) return;
      const frase = termos.join(' ');
      const achados = itens.map((x) => {
        if (!termos.every((t) => x.pt.includes(t) || x.px.includes(t))) return null;
        let n = termos.reduce((s, t) => s + (x.pt.includes(t) ? 12 : 0) + Math.min(5, x.px.split(t).length - 1), 0);
        if (termos.length > 1 && x.px.includes(frase)) n += 10;
        return { x, n };
      }).filter(Boolean).sort((a, b) => b.n - a.n);
      if (!achados.length) { aviso(`Nada encontrado para “${campo.value}”. Tente uma palavra só, ou o termo em inglês.`); return; }
      const total = document.createElement('p');
      total.textContent = achados.length > 40 ? `${achados.length} trechos. Mostrando os 40 primeiros.` : `${achados.length} ${achados.length === 1 ? 'trecho' : 'trechos'}`;
      saida.replaceChildren(total, ...achados.slice(0, 40).map(({ x }) => {
        const a = document.createElement('a');
        a.className = 'res';
        a.href = x.arq + (x.anc ? '#' + x.anc : '');
        const b = document.createElement('b');
        b.textContent = `${x.rot}: ${x.tit}`;
        a.append(b, trecho(x, termos));
        return a;
      }));
    };
    let espera = 0;
    campo.addEventListener('input', () => { clearTimeout(espera); espera = setTimeout(buscar, 160); });
    $('#abrir-busca').addEventListener('click', () => { abrir('busca'); campo.focus(); carregar().catch(() => {}); });
    addEventListener('keydown', (ev) => {
      if (ev.key === '/' && !ev.target.closest('input,textarea') && !$('dialog[open]')) { ev.preventDefault(); $('#abrir-busca').click(); }
    });
  }
}
