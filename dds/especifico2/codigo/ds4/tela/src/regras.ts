export function emAberto(chamado) {
  return chamado.situacao === "ABERTO" || chamado.situacao === "EM_ATENDIMENTO";
}

export function filtrar(chamados, texto) {
  const procurado = texto.trim().toLowerCase();
  return chamados.filter((chamado) =>
    `${chamado.sala} ${chamado.problema}`.toLowerCase().includes(procurado));
}

export function ordenar(chamados) {
  return [...chamados].sort((a, b) => a.venceEm.localeCompare(b.venceEm));
}

export function resumir(chamados) {
  const abertos = chamados.filter(emAberto).length;
  const atrasados = chamados.filter((chamado) => chamado.atrasado).length;
  return `abertos: ${abertos} | atrasados: ${atrasados} | no prazo: ${abertos - atrasados}`;
}

export function emPalavras(chamado) {
  const prazo = new Date(chamado.venceEm).toLocaleString("pt-BR",
    { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" });
  if (chamado.situacao === "RESOLVIDO") {
    return "Resolvido: confira se ficou bom";
  }
  if (chamado.situacao === "FECHADO") {
    return "Fechado";
  }
  return chamado.atrasado ? `Atrasado: venceu em ${prazo}` : `Resolver até ${prazo}`;
}

export function conferir(novo) {
  const erros = {};
  const problema = novo.problema.trim();
  if (novo.sala.trim() === "" || novo.sala.trim().length > 40) {
    erros.sala = "Escreva a sala, como Lab 2 ou 105";
  }
  if (problema.length < 5 || problema.length > 300) {
    erros.problema = "Conte o que aconteceu, com 5 a 300 letras";
  }
  if (novo.salaInteira === null) {
    erros.salaInteira = "Diga se afeta a sala inteira";
  }
  if (novo.impede === null) {
    erros.impede = "Diga se impede alguém de trabalhar";
  }
  return erros;
}
