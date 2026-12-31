import { expect, test, type Page } from "@playwright/test";
import { abrirChamado, entrarComo, unico } from "./pessoas";

test("sem entrar, a API não conta nada", async ({ request }) => {
  for (const endereco of ["/api/chamados", "/api/chamados/1", "/api/eu"]) {
    expect((await request.get(endereco)).status()).toBe(401);
  }
});

test("Ana não lê o chamado do Bruno, nem pelo endereço", async ({ page }) => {
  throw new Error("escreva no Passo 4");
});

test("o que a pessoa escreve aparece como texto, e não vira página", async ({ page }) => {
  throw new Error("escreva no Passo 5");
});

test("depois de cinco senhas erradas, a porta fecha por um minuto", async ({ page }) => {
  throw new Error("escreva no Passo 5");
});

/** O código que a tela manda junto de cada mudança. Sem ele, a API responde 403 a qualquer pedido. */
async function codigoDaTela(page: Page): Promise<string> {
  const cookies = await page.context().cookies();
  return cookies.find((um) => um.name === "XSRF-TOKEN")?.value ?? "";
}
