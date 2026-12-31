import { render, screen } from "@testing-library/react";
import Previsao from "./Previsao";

const servidor = vi.fn<typeof fetch>();

beforeEach(() => {
  servidor.mockReset();
  vi.stubGlobal("fetch", servidor);
});

test("num dia bom, mostra a previsão", async () => {
  servidor.mockResolvedValue(Response.json({ cidade: "Ilhabela", minima: 18, maxima: 27 }));
  render(<Previsao cidade="Ilhabela" />);
  expect(await screen.findByText("De 18 a 27 graus")).toBeVisible();
  expect(screen.queryByRole("status")).toBeNull();
});

test("sem rede, para de dizer que está buscando", async () => {
  servidor.mockRejectedValue(new TypeError("Failed to fetch"));
  render(<Previsao cidade="Ilhabela" />);
  expect(await screen.findByRole("alert")).toBeVisible();
  expect(screen.queryByRole("status")).toBeNull();
});

test("resposta 500 é falha, e não previsão", async () => {
  servidor.mockResolvedValue(Response.json({ status: 500 }, { status: 500 }));
  render(<Previsao cidade="Ilhabela" />);
  expect(await screen.findByRole("alert")).toBeVisible();
  expect(screen.queryByText(/graus/)).toBeNull();
});

test("nome com espaço e acento chega inteiro ao servidor", async () => {
  servidor.mockResolvedValue(Response.json({ cidade: "São Tomé & Cia", minima: 9, maxima: 20 }));
  render(<Previsao cidade="São Tomé & Cia" />);
  await screen.findByText("De 9 a 20 graus");
  const endereco = new URL(String(servidor.mock.calls[0][0]), "http://localhost");
  expect(endereco.searchParams.get("cidade")).toBe("São Tomé & Cia");
});
