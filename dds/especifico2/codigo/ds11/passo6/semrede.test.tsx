import { act, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import App from "./App";
import { ANA, chamadosDeExemplo } from "./dados";
import { lerRascunho } from "./rascunho";

const servidor = vi.fn<typeof fetch>();
const SEM_REDE = new TypeError("Failed to fetch");

beforeEach(() => {
  servidor.mockReset();
  vi.stubGlobal("fetch", servidor);
});

afterEach(() => vi.restoreAllMocks());

function responde(corpo: unknown, codigo = 200) {
  servidor.mockResolvedValueOnce(
    corpo === undefined ? new Response(null, { status: codigo }) : Response.json(corpo, { status: codigo }));
}

function ligar(endereco = "/") {
  return render(<MemoryRouter initialEntries={[endereco]}><App /></MemoryRouter>);
}

/** Finge que o aparelho perdeu ou achou a rede, e avisa a página, como o navegador faz. */
function rede(ligada: boolean) {
  vi.spyOn(navigator, "onLine", "get").mockReturnValue(ligada);
  act(() => {
    window.dispatchEvent(new Event(ligada ? "online" : "offline"));
  });
}

test("a faixa aparece quando a rede cai e some quando ela volta", async () => {
  responde(ANA);
  ligar("/novo");
  await screen.findByLabelText("Sala");
  rede(false);
  expect(screen.getByText(/^Sem internet/)).toBeVisible();
  rede(true);
  expect(screen.queryByText(/^Sem internet/)).not.toBeInTheDocument();
});

test("se a busca nova falha, a lista de antes fica, com a hora", async () => {
  responde(ANA);
  responde(chamadosDeExemplo);
  ligar();
  await screen.findByText(/Sem internet em todos/);
  servidor.mockRejectedValueOnce(SEM_REDE);
  await userEvent.click(screen.getByRole("button", { name: "Atualizar" }));
  expect(await screen.findByText(/O que você vê é de \d\d:\d\d/)).toBeVisible();
  expect(screen.getAllByRole("listitem")).toHaveLength(3);
});

test("quando a rede volta, a lista se atualiza sozinha", async () => {
  responde(ANA);
  responde(chamadosDeExemplo);
  ligar();
  await screen.findByText(/Sem internet em todos/);
  rede(false);
  responde([]);
  rede(true);
  expect(await screen.findByText("Nenhum chamado para mostrar.")).toBeVisible();
});

test("abrir sem rede espera, e continua sozinho quando ela volta", async () => {
  rede(false);
  ligar();
  expect(await screen.findByText(/a tela continua sozinha/)).toBeVisible();
  expect(servidor).not.toHaveBeenCalled();
  responde(ANA);
  responde(chamadosDeExemplo);
  rede(true);
  expect(await screen.findByText(/Ana, solicitante/)).toBeVisible();
});

test("o rascunho sobrevive a fechar o aplicativo, com o mesmo código", async () => {
  responde(ANA);
  const { unmount } = ligar("/novo");
  await userEvent.type(await screen.findByLabelText("Sala"), "105");
  const { codigo } = lerRascunho("ana");
  unmount();
  responde(ANA);
  ligar("/novo");
  expect(await screen.findByLabelText("Sala")).toHaveValue("105");
  expect(lerRascunho("ana").codigo).toBe(codigo);
});

test("sair apaga o rascunho deste aparelho", async () => {
  responde(ANA);
  ligar("/novo");
  await userEvent.type(await screen.findByLabelText("Sala"), "105");
  responde(undefined, 204);
  responde(undefined, 401);
  await userEvent.click(screen.getByRole("button", { name: "Sair" }));
  await screen.findByRole("heading", { name: "Entrar" });
  expect(localStorage).toHaveLength(0);
});
