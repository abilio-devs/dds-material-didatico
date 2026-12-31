// A página de um chamado: o número vem no endereço, e o resto vem do servidor.
const numero = Number(new URLSearchParams(location.search).get("numero"));
const botao = document.querySelector("#acao");
const aviso = document.querySelector("#aviso");
let chamado;

// A tabela de estados do MD5: em cada situação, o próximo passo e as palavras do botão.
const PROXIMO = {
  ABERTO: { acao: "assumir", texto: "Assumir" },
  EM_ATENDIMENTO: { acao: "resolver", texto: "Marcar como resolvido" },
  RESOLVIDO: { acao: "confirmar", texto: "Ficou bom" }
};

function escrever(seletor, texto) {
  document.querySelector(seletor).textContent = texto;
}

function mostrar() {
  document.title = `Chamado ${chamado.numero} | Help Desk`;
  escrever("h1", `#${chamado.numero} ${chamado.problema}`);
  escrever("#situacao", emPalavras(chamado));
  escrever("#sala", chamado.sala);
  escrever("#prioridade", chamado.prioridade);
  escrever("#aberto", new Date(chamado.abertoEm).toLocaleString("pt-BR"));
  document.querySelector("#dados").hidden = false;

  const proximo = PROXIMO[chamado.situacao];
  botao.hidden = proximo === undefined;
  botao.textContent = proximo?.texto ?? "";
}

async function carregar() {
  try {
    chamado = await lerChamado(numero);
    mostrar();
  } catch (erro) {
    escrever("h1", "Não consegui abrir o chamado");
    aviso.textContent = erro.message;
  }
}

botao.addEventListener("click", async () => {
  botao.disabled = true;
  try {
    chamado = await mudarChamado(numero, PROXIMO[chamado.situacao].acao);
    aviso.textContent = "Pronto, gravado.";
    mostrar();
  } catch (erro) {
    await carregar();
    aviso.textContent = `${erro.message}. Atualizei a página.`;
  } finally {
    botao.disabled = false;
  }
});

carregar();
