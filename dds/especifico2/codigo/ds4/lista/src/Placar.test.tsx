import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import Placar from "./Placar";

async function apertar(nome: string, vezes = 1) {
  for (let i = 0; i < vezes; i++) {
    await userEvent.click(screen.getByRole("button", { name: nome }));
  }
}

test("começa em 0 x 0, com empate", () => {
  render(<Placar />);
  expect(screen.getByRole("status")).toHaveTextContent("0 x 0");
  expect(screen.getByText("Empate")).toBeVisible();
});

test("cada botão marca um ponto", async () => {
  render(<Placar />);
  await apertar("Ponto da casa", 2);
  await apertar("Ponto da visita");
  expect(screen.getByRole("status")).toHaveTextContent("2 x 1");
});

test("diz quem está na frente", async () => {
  render(<Placar />);
  await apertar("Ponto da visita");
  expect(screen.getByText("A visita está na frente")).toBeVisible();
});

test("zerar volta tudo para o começo", async () => {
  render(<Placar />);
  await apertar("Ponto da casa");
  await apertar("Ponto da visita", 3);
  await apertar("Zerar");
  expect(screen.getByRole("status")).toHaveTextContent("0 x 0");
});
