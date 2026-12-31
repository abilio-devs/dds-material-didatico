import assert from "node:assert/strict";
import test from "node:test";
import { decidir } from "./decidir.mjs";

// Cada achado diz o impacto (1 a 3), se há um jeito de contornar, e o prazo e o dono do conserto.
const leve = { titulo: "Texto apagado", impacto: 1, contorno: true, dono: "Ana", prazo: "2028-11-20" };
const medio = { titulo: "Foco invisível", impacto: 2, contorno: true, dono: "Beto", prazo: "2028-11-14" };
const grave = { titulo: "Lê o chamado dos outros", impacto: 3, contorno: false, dono: "Caio", prazo: "2028-11-12" };

test("sem achados, libera", () => {
  assert.deepEqual(decidir([]), { decisao: "libera", porque: [] });
});

test("achado leve não segura a versão, mas aparece", () => {
  assert.deepEqual(decidir([leve]), { decisao: "libera", porque: ["Texto apagado"] });
});

test("achado médio com contorno, dono e prazo libera com condições", () => {
  assert.deepEqual(decidir([leve, medio]), { decisao: "libera com condições", porque: ["Foco invisível"] });
});

test("médio sem dono não é condição, é esperança: não libera", () => {
  assert.equal(decidir([{ ...medio, dono: null }]).decisao, "não libera");
  assert.equal(decidir([{ ...medio, prazo: null }]).decisao, "não libera");
});

test("médio sem contorno não libera", () => {
  assert.equal(decidir([{ ...medio, contorno: false }]).decisao, "não libera");
});

test("um grave basta, e só ele aparece no porquê", () => {
  assert.deepEqual(decidir([medio, grave, leve]), { decisao: "não libera", porque: ["Lê o chamado dos outros"] });
});
