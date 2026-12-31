import assert from "node:assert/strict";
import { test } from "node:test";
import { dias, preco, rotulo } from "./entrega.mjs";

test("correio", () => assert.deepEqual([preco("correio", 3), dias("correio"), rotulo("correio")], [18, 5, "Pelo correio"]));
test("moto", () => assert.deepEqual([preco("moto", 3), dias("moto"), rotulo("moto")], [18, 1, "De moto"]));
test("retirada", () => assert.deepEqual([preco("retirada", 3), dias("retirada"), rotulo("retirada")], [0, 0, "Você retira"]));
test("o que não existe é recusado", () => {
  assert.throws(() => preco("foguete", 1), /desconhecido/);
  assert.throws(() => dias("toString"), /desconhecido/);
});
test("a novidade: bicicleta custa 4, qualquer peso, e chega em 1 dia", () => {
  assert.deepEqual([preco("bicicleta", 3), dias("bicicleta"), rotulo("bicicleta")], [4, 1, "De bicicleta"]);
});
