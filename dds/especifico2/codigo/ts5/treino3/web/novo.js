// A página do chamado novo: confere, mostra os erros e envia ao servidor.
const formulario = document.querySelector("#novo");
const botao = formulario.querySelector("button");
const aviso = document.querySelector("#aviso");
formulario.noValidate = true;

function mostrarErros(erros) {
  for (const lugar of formulario.querySelectorAll(".erro")) {
    const nome = lugar.dataset.campo;
    lugar.textContent = erros[nome] ?? "";
    for (const campo of formulario.querySelectorAll(`[name="${nome}"]`)) {
      campo.setAttribute("aria-invalid", nome in erros);
    }
  }
  formulario.querySelector('[aria-invalid="true"]')?.focus();
}

async function enviar(dados) {
  botao.disabled = true;
  aviso.textContent = "Enviando…";
  try {
    const novo = await abrirChamado(dados);
    location.href = `chamado.html?numero=${novo.numero}`;
  } catch (erro) {
    aviso.textContent = erro.message;
    mostrarErros(erro.campos ?? {});
  } finally {
    botao.disabled = false;
  }
}

formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
  const dados = Object.fromEntries(new FormData(formulario));
  const erros = conferirChamado(dados);
  mostrarErros(erros);
  if (Object.keys(erros).length === 0) {
    enviar(dados);
  }
});
