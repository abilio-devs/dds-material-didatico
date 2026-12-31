// O que a página precisa saber. Prioridade, prazo e atraso são do Java.

function emAberto(chamado) {
  return chamado.situacao === "ABERTO" || chamado.situacao === "EM_ATENDIMENTO";
}

function filtrar(chamados, texto) {
  const procurado = texto.trim().toLowerCase();
  return chamados.filter((chamado) =>
    chamado.sala.toLowerCase().includes(procurado) || chamado.problema.includes(procurado));
}

function ordenar(chamados) {
  return [...chamados].sort((a, b) => new Date(a.abertoEm) - new Date(b.abertoEm));
}

function contarPorSala(chamados) {
  const contagem = {};
  for (const chamado of chamados) {
    contagem[chamado.sala] = (contagem[chamado.sala] ?? 0) + 1;
  }
  return contagem;
}

function resumir(chamados) {
  const abertos = chamados.filter(emAberto).length;
  const atrasados = chamados.filter((chamado) => chamado.atrasado).length;
  return `abertos: ${abertos} | atrasados: ${atrasados} | no prazo: ${abertos - atrasados}`;
}

function emPalavras(chamado) {
  const prazo = new Date(chamado.venceEm).toLocaleString("pt-BR",
    { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" });
  if (chamado.situacao === "RESOLVIDO") {
    return "Resolvido: confira se ficou bom";
  }
  if (chamado.situacao === "FECHADO") {
    return "Fechado";
  }
  if (chamado.atrasado) {
    return `Atrasado: venceu em ${prazo}`;
  }
  return chamado.tecnico === null ? `Esperando um técnico, até ${prazo}` : `Com ${chamado.tecnico} até ${prazo}`;
}

function conferirChamado(dados) {
  const erros = {};
  if (dados.sala.trim() === "") {
    erros.sala = "Escreva a sala, como Lab 2 ou 105";
  }
  if (dados.problema.trim().length < 5) {
    erros.problema = "Conte o que aconteceu, com 5 a 300 letras";
  }
  if (dados.salaInteira !== "s" && dados.salaInteira !== "n") {
    erros.salaInteira = "Diga se afeta a sala inteira";
  }
  if (dados.impede !== "s" && dados.impede !== "n") {
    erros.impede = "Diga se impede alguém de trabalhar";
  }
  return erros;
}
