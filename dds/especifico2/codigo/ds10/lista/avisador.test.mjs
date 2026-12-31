import assert from "node:assert/strict";
import { test } from "node:test";
import { criarAvisador } from "./avisador.mjs";

test("todos os que escutam recebem o fato", () => {
  const { escutar, contar } = criarAvisador();
  const ouvidos = [];
  escutar((fato) => ouvidos.push(`a:${fato}`));
  escutar((fato) => ouvidos.push(`b:${fato}`));
  contar("chegou");
  assert.deepEqual(ouvidos, ["a:chegou", "b:chegou"]);
});

test("sem ninguém escutando, nada acontece", () => {
  assert.doesNotThrow(() => criarAvisador().contar("chegou"));
});

test("dá para parar de escutar", () => {
  const { escutar, contar } = criarAvisador();
  const ouvidos = [];
  const parar = escutar((fato) => ouvidos.push(fato));
  parar();
  contar("chegou");
  assert.deepEqual(ouvidos, []);
});

test("o erro de um não cala os outros", () => {
  const { escutar, contar } = criarAvisador();
  const ouvidos = [];
  escutar(() => { throw new Error("quebrei"); });
  escutar((fato) => ouvidos.push(fato));
  contar("chegou");
  assert.deepEqual(ouvidos, ["chegou"]);
});
