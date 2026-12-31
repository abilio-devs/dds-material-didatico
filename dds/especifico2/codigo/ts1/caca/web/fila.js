// A página da fila: pede a lista ao servidor e monta os cartões.
const lista = document.querySelector("#fila");
const busca = document.querySelector("#busca");
const resumo = document.querySelector("#resumo");
const salas = document.querySelector("#salas");
let chamados = [];

function criar(etiqueta, texto, classe) {
  const elemento = document.createElement(etiqueta);
  elemento.textContent = texto;
  if (classe) {
    elemento.className = classe;
  }
  return elemento;
}

function montarCartao(chamado) {
  const cartao = criar("li", "", "cartao");
  cartao.classList.toggle("atrasado", chamado.atrasado);

  const link = criar("a", `#${chamado.numero} ${chamado.problema}`);
  link.href = `chamado.html?numero=${chamado.numero}`;
  link.innerHTML = `#${chamado.numero} ${chamado.problema}`;
  const titulo = criar("h2", "");
  titulo.append(link);

  cartao.append(
    titulo,
    criar("p", `${chamado.sala} · prioridade ${chamado.prioridade}`),
    criar("p", emPalavras(chamado), "situacao"));
  return cartao;
}

function desenhar() {
  const visiveis = ordenar(filtrar(chamados.filter(emAberto), busca.value));
  lista.replaceChildren(...visiveis.map(montarCartao));
  if (visiveis.length > 0) {
    resumo.textContent = resumir(chamados);
  } else if (busca.value.trim() === "") {
    resumo.textContent = "Nenhum chamado aberto agora.";
  } else {
    resumo.textContent = `Nenhum chamado com “${busca.value}”. Tente só o nome da sala.`;
  }
}

function desenharSalas() {
  for (const [sala, quantos] of Object.entries(contarPorSala(chamados))) {
    const linha = criar("tr", "");
    const nome = criar("th", sala);
    nome.scope = "row";
    linha.append(nome, criar("td", quantos));
    salas.append(linha);
  }
}

async function carregar() {
  resumo.textContent = "Carregando…";
  try {
    chamados = await lerChamados();
    desenhar();
    desenharSalas();
  } catch (erro) {
    resumo.textContent = erro.message;
  }
}

busca.addEventListener("input", desenhar);
carregar();
