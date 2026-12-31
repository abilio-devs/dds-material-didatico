import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import Compartilhar from "./Compartilhar";

afterEach(() => vi.unstubAllGlobals());

async function clicar(pecas: object) {
  const pessoa = userEvent.setup();
  vi.stubGlobal("navigator", pecas);
  render(<Compartilhar titulo="Chamado 41" />);
  await pessoa.click(screen.getByRole("button", { name: "Mandar o link" }));
}

test("onde o aparelho sabe compartilhar, usa o que ele tem", async () => {
  const share = vi.fn().mockResolvedValue(undefined);
  await clicar({ share });
  expect(share).toHaveBeenCalledWith({ title: "Chamado 41", url: window.location.href });
});

test("onde não sabe, copia e diz que copiou", async () => {
  const writeText = vi.fn().mockResolvedValue(undefined);
  await clicar({ clipboard: { writeText } });
  expect(await screen.findByText("Link copiado.")).toBeVisible();
});
