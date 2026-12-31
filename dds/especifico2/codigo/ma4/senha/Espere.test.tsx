import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import Entrar from "./Entrar";

test("quem errou demais lê quanto esperar, e não que a senha está errada", async () => {
  const detail = "Muitas tentativas. Espere 2 min e tente de novo, ou fale com a equipe.";
  vi.stubGlobal("fetch", () => Promise.resolve(Response.json({ status: 429, detail }, { status: 429 })));
  render(<Entrar aoEntrar={async () => {}} />);
  await userEvent.type(screen.getByLabelText("Usuário"), "ana");
  await userEvent.type(screen.getByLabelText("Senha"), "bolo de milho");
  await userEvent.click(screen.getByRole("button", { name: "Entrar" }));
  expect(await screen.findByRole("alert")).toHaveTextContent(detail);
});
