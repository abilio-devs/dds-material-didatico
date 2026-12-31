import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import App from "./App";
import { ANA, CARLA, chamadosDeExemplo } from "./dados";

const servidor = vi.fn<typeof fetch>();

beforeEach(() => {
  servidor.mockReset();
  vi.stubGlobal("fetch", servidor);
  document.cookie = "XSRF-TOKEN=abc123";
});

function responde(codigo: number, corpo?: unknown) {
  servidor.mockResolvedValueOnce(
    corpo === undefined ? new Response(null, { status: codigo }) : Response.json(corpo, { status: codigo }));
}

async function preencherEEntrar(usuario: string, senha: string) {
  await userEvent.type(await screen.findByLabelText("Usuário"), usuario);
  await userEvent.type(screen.getByLabelText("Senha"), senha);
  await userEvent.click(screen.getByRole("button", { name: "Entrar" }));
}

test("quem não entrou vê a porta, e não a fila", async () => {
  responde(401);
  render(<App />);
  expect(await screen.findByRole("heading", { name: "Entrar" })).toBeVisible();
  expect(screen.queryByText("Fila de chamados")).not.toBeInTheDocument();
});

test("quem entra vê o próprio nome e a fila", async () => {
  responde(401);
  render(<App />);
  await screen.findByLabelText("Usuário");
  responde(204);
  responde(200, CARLA);
  responde(200, chamadosDeExemplo);
  await preencherEEntrar("Carla", "chuva fina no telhado");
  expect(await screen.findByText(/Carla, equipe técnica/)).toBeVisible();
  expect(await screen.findByText(/Sem internet/)).toBeVisible();
  const opcoes = servidor.mock.calls[1][1]!;
  expect(String(opcoes.body)).toBe("usuario=carla&senha=chuva+fina+no+telhado");
  expect(opcoes.headers).toEqual({ "X-XSRF-TOKEN": "abc123" });
});

test("se a sessão acaba no meio, o que foi escrito volta depois de entrar", async () => {
  responde(200, ANA);
  responde(200, chamadosDeExemplo);
  render(<App />);
  await userEvent.type(await screen.findByLabelText("Sala"), "105");
  await screen.findByText(/Sem internet/);
  responde(401);
  await userEvent.click(screen.getByRole("button", { name: "Atualizar a fila" }));
  expect(await screen.findByText(/A sua sessão acabou/)).toBeVisible();
  expect(screen.getByLabelText("Sala")).not.toBeVisible();
  responde(204);
  responde(200, ANA);
  await preencherEEntrar("ana", "bolo de milho quente");
  expect(await screen.findByText(/Ana, solicitante/)).toBeVisible();
  expect(screen.getByLabelText("Sala")).toHaveValue("105");
});

// Falta um teste, e é seu: com a senha errada, a mensagem não diz qual dos dois errou,
// o usuário continua escrito e a senha some.
