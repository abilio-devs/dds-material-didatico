import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import App from "./App";

function cartoes() {
  return within(screen.getByRole("list")).queryAllByRole("listitem");
}

test("mostra os abertos, do que vence antes para o que vence depois", () => {
  render(<App />);
  expect(cartoes()).toHaveLength(3);
  expect(cartoes()[0]).toHaveTextContent("Sem internet");
  expect(cartoes()[0]).toHaveTextContent("Atrasado");
});

test("formulário vazio mostra quatro erros e não abre nada", async () => {
  render(<App />);
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(screen.getByText("Escreva a sala, como Lab 2 ou 105")).toBeVisible();
  expect(screen.getByText("Diga se impede alguém de trabalhar")).toBeVisible();
  expect(cartoes()).toHaveLength(3);
});

// Faltam dois testes, e eles são seus: a busca enquanto a pessoa digita e o chamado certo que entra na fila.
