import assert from "node:assert/strict";
import test from "node:test";
import { contraste, emPartes, luminancia, serve } from "./contraste.mjs";

const perto = (obtido, esperado) => assert.ok(Math.abs(obtido - esperado) < 0.01, `${obtido} devia ser ${esperado}`);

test("separa vermelho, verde e azul", () => {
  assert.deepEqual(emPartes("#154193"), [21, 65, 147]);
});

test("o verde brilha mais que o vermelho", () => {
  perto(luminancia("#ff0000"), 0.2126);
  perto(luminancia("#00ff00"), 0.7152);
});

test("preto no branco é 21, em qualquer ordem", () => {
  perto(contraste("#ffffff", "#000000"), 21);
  perto(contraste("#000000", "#ffffff"), 21);
});

test("cinza claro no branco não serve para texto comum", () => {
  assert.equal(serve("#949494", "#ffffff"), false);
});

test("o mesmo cinza serve para texto grande", () => {
  assert.equal(serve("#949494", "#ffffff", true), true);
});
