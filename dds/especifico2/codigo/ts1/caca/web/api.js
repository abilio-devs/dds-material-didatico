// Conversa com o servidor. É o único arquivo que usa fetch.
async function pedir(caminho, opcoes) {
  let resposta;
  try {
    resposta = await fetch(caminho, opcoes);
  } catch {
    throw new Error("Não consegui falar com o servidor. Confira se ele está ligado.");
  }
  const corpo = await resposta.json();
  if (!resposta.ok) {
    const erro = new Error(corpo.erro);
    erro.campos = corpo.campos ?? {};
    throw erro;
  }
  return corpo;
}

function lerChamados() {
  return pedir("/api/chamados");
}

function lerChamado(numero) {
  return pedir(`/api/chamados/${numero}`);
}

function abrirChamado(dados) {
  return pedir("/api/chamados", { method: "POST", body: new URLSearchParams(dados) });
}

function mudarChamado(numero, acao) {
  return pedir(`/api/chamados/${numero}/${acao}`, { method: "POST" });
}
