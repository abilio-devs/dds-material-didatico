/** O tempo que p por cento dos pedidos não passaram. percentil([10, 20, 30, 40], 50) é 20. */
export function percentil(tempos, p) {
  throw new Error("escreva o percentil, no Passo 2");
}

/** Junta os pedidos, no formato { tempo, deuCerto }. Quem falhou conta como erro, e não como resposta rápida. */
export function resumir(pedidos) {
  const tempos = pedidos.filter((um) => um.deuCerto).map((um) => um.tempo);
  return {
    pedidos: pedidos.length,
    erros: pedidos.length - tempos.length,
    media: tempos.length > 0 ? tempos.reduce((soma, tempo) => soma + tempo, 0) / tempos.length : null,
    p50: percentil(tempos, 50),
    p95: percentil(tempos, 95),
    pior: percentil(tempos, 100),
  };
}
