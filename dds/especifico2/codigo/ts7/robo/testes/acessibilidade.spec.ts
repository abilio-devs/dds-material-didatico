import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import { entrarComo, unico } from "./pessoas";

/** O que o axe acha nesta página, em frases curtas. */
async function achados(page: Page): Promise<string[]> {
  const { violations } = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa"]).analyze();
  return violations.map((regra) => `${regra.id}: ${regra.help} (${regra.nodes.length} lugares)`);
}

test("o axe não acha nada na entrada, na fila nem no formulário", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Entrar" })).toBeVisible();
  expect(await achados(page)).toEqual([]);
  throw new Error("faltam a fila e o formulário, no Passo 6");
});

test("quem usa o teclado vê onde está", async ({ page }) => {
  throw new Error("escreva no Passo 7");
});
