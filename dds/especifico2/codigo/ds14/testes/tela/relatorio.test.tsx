import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import { DAVI } from "./dados";
import Rotas from "./Rotas";
import { ContextoDaSessao } from "./sessao";

const servidor = vi.fn<typeof fetch>();

beforeEach(() => {
  servidor.mockReset();
  vi.stubGlobal("fetch", servidor);
});

function abrirEm(endereco: string) {
  render(
    <MemoryRouter initialEntries={[endereco]}>
      <ContextoDaSessao value={{ eu: DAVI, entradas: 1, aoPerderSessao: () => {} }}><Rotas /></ContextoDaSessao>
    </MemoryRouter>,
  );
}

test("uma tabela com nome, e a sala como título da linha", async () => {
  servidor.mockResolvedValueOnce(Response.json([{ sala: "Lab 2", chamados: 7, altas: 3 }]));
  abrirEm("/relatorio?mes=2027-10");
  const tabela = await screen.findByRole("table", { name: /outubro de 2027/ });
  const linha = within(tabela).getByRole("row", { name: "Lab 2 7 3" });
  expect(within(linha).getByRole("rowheader")).toHaveTextContent("Lab 2");
  expect(servidor.mock.calls[0][0]).toBe("/api/relatorios/salas?mes=2027-10");
});

test("de dezembro para janeiro, o ano vira", async () => {
  servidor.mockImplementation(async () => Response.json([]));
  abrirEm("/relatorio?mes=2027-12");
  expect(await screen.findByText("Nenhum chamado neste mês.")).toBeVisible();
  await userEvent.click(screen.getByRole("button", { name: "Mês seguinte" }));
  expect(await screen.findByText("janeiro de 2028")).toBeVisible();
  expect(servidor.mock.lastCall![0]).toBe("/api/relatorios/salas?mes=2028-01");
});

test("um mês impossível no endereço não chega à API", async () => {
  servidor.mockImplementation(async () => Response.json([]));
  abrirEm("/relatorio?mes=2027-13");
  await screen.findByText("Nenhum chamado neste mês.");
  expect(servidor.mock.calls[0][0]).not.toContain("2027-13");
});
