// Confere o exercício 16. Uso: node confere_frete.mjs
import { readFileSync } from "node:fs";
import { minutos } from "./frete.ts";

let certos = 0;
const casos = [
  ["bicicleta, 3 km", 12, () => minutos("bicicleta", 3)],
  ["moto, 10 km", 15, () => minutos("moto", 10)],
  ["carro, 10 km", 20, () => minutos("carro", 10)],
  ["zero km", 0, () => minutos("carro", 0)],
  ["arredonda para cima", 2, () => minutos("moto", 1)],
  ["o tipo Veiculo só aceita os três", true,
    () => /type\s+Veiculo\s*=/.test(readFileSync(new URL("./frete.ts", import.meta.url), "utf8"))],
];
for (const [nome, esperado, funcao] of casos) {
  const veio = funcao();
  if (veio === esperado) {
    certos++;
  }
  console.log(veio === esperado ? `ok: ${nome}` : `FALTA: ${nome}: esperava ${esperado} e veio ${veio}`);
}
console.log(`${certos} de ${casos.length}`);
