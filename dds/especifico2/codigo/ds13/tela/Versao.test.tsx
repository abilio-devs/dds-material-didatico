import { render, screen } from "@testing-library/react";
import Versao from "./Versao";

test("mostra as sete primeiras letras do commit", async () => {
  vi.stubGlobal("fetch", async () => Response.json({ versao: "abc1234def5678" }));
  render(<Versao />);
  expect(await screen.findByText("Versão abc1234")).toBeVisible();
});

test("se a API não responder, a página continua igual", async () => {
  vi.stubGlobal("fetch", async () => { throw new TypeError("sem rede"); });
  const { container } = render(<Versao />);
  await Promise.resolve();
  expect(container).toBeEmptyDOMElement();
});
