import { expect, test } from "@playwright/test";
import { comoAchar } from "./achar";

// Estes testes não abrem o navegador: conferem só a função.

test("papel e nome ganham de tudo", () => {
  expect(comoAchar({ papel: "button", nome: "Entrar", texto: "Entrar", css: ".azul" }))
    .toBe('getByRole("button", { name: "Entrar" })');
});

test("campo de formulário vai pelo rótulo", () => {
  expect(comoAchar({ rotulo: "Sala", css: "#sala" })).toBe('getByLabel("Sala")');
});

test("o rótulo ganha do papel sem nome", () => {
  expect(comoAchar({ papel: "textbox", rotulo: "Sala" })).toBe('getByLabel("Sala")');
});

test("aviso solto vai pelo texto", () => {
  expect(comoAchar({ texto: "Com Carla", testid: "quem" })).toBe('getByText("Com Carla")');
});

test("sem nada que a pessoa veja, vale o data-testid", () => {
  expect(comoAchar({ testid: "grafico", css: "div > div" })).toBe('getByTestId("grafico")');
});

test("só com CSS, recusa e pede para melhorar a tela", () => {
  expect(() => comoAchar({ css: "div:nth-child(3)" })).toThrow(/rótulo ou um data-testid/);
});
