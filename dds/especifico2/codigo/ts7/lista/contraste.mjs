// A conta de contraste da WCAG, com quatro erros. Os testes estão em contraste.test.mjs.

/** "#154193" vira [21, 65, 147]. */
export function emPartes(cor) {
  return [cor.slice(1, 3), cor.slice(2, 4), cor.slice(5, 7)].map((parte) => parseInt(parte, 16));
}

/** Quanto a cor brilha para o olho: 0 é preto, e 1 é branco. */
export function luminancia(cor) {
  const [r, g, b] = emPartes(cor)
    .map((parte) => parte / 255)
    .map((valor) => valor <= 0.04045 ? valor / 12.92 : ((valor + 0.055) / 1.055) ** 2.4);
  return 0.7152 * r + 0.2126 * g + 0.0722 * b;
}

/** De 1, sem contraste nenhum, até 21, preto no branco. A ordem das cores não importa. */
export function contraste(uma, outra) {
  return (luminancia(uma) + 0.05) / (luminancia(outra) + 0.05);
}

/** Texto comum pede 4,5. Texto grande pede 3. */
export function serve(texto, fundo, grande = false) {
  return contraste(texto, fundo) > (grande ? 4.5 : 3);
}
