// Os preços estão em centavos. O dia vai de 0 (domingo) a 6 (sábado).
export const est = { pao: 40, bolo: 3, cafe: 25 };
const p = { pao: 90, bolo: 3500, cafe: 600 };

export function f(l, d) {
  let t = 0;
  for (let i = 0; i < l.length; i++) {
    if (d === 2) {
      if (l[i].n === "pao") {
        t = t + Math.round((p[l[i].n] * l[i].q) / 2);
      } else {
        t = t + p[l[i].n] * l[i].q;
      }
    } else {
      t = t + p[l[i].n] * l[i].q;
    }
    est[l[i].n] = est[l[i].n] - l[i].q;
  }
  console.log("total " + t);
  return t;
}
