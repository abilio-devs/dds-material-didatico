const { test } = require("node:test");
const assert = require("node:assert");
const { mural } = require("./mural.js");

test("sem escolher a sala, aparecem todos", () => assert.equal(mural([]).length, 2));

test("escolhendo a sala, aparece só o dela", () => assert.equal(mural(["--sala=3"]).length, 1));

test("a data vira o mês do jeito certo", () =>
  assert.deepEqual(mural(["--sala=7"]), ["Projetor em conserto (até 02/11/2027)"]));
