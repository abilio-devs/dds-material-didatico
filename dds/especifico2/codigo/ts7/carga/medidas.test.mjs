import assert from "node:assert/strict";
import test from "node:test";
import { percentil, resumir } from "./medidas.mjs";

test("metade dos quatro tempos fica até 20", () => {
  assert.equal(percentil([10, 20, 30, 40], 50), 20);
});

test("ordena como número, e não como texto", () => {
  assert.equal(percentil([100, 9, 20], 100), 100);
  assert.equal(percentil([100, 9, 20], 1), 9);
});

test("95 de cem", () => {
  assert.equal(percentil(Array.from({ length: 100 }, (_, i) => i + 1), 95), 95);
});

test("um tempo só serve para todos", () => {
  assert.equal(percentil([7], 95), 7);
});

test("sem tempos, não inventa número", () => {
  assert.equal(percentil([], 95), null);
});

test("não bagunça a lista de quem chamou", () => {
  const tempos = [3, 1, 2];
  percentil(tempos, 50);
  assert.deepEqual(tempos, [3, 1, 2]);
});

test("a recusa rápida não melhora a média", () => {
  const resumo = resumir([{ tempo: 100, deuCerto: true }, { tempo: 1, deuCerto: false }]);
  assert.equal(resumo.erros, 1);
  assert.equal(resumo.media, 100);
});
