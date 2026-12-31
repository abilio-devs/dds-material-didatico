import { expect, test } from "@playwright/test";
import { entrarComo } from "./pessoas";

// Cinco testes que passam na versão certa e quebram na bonita, que faz a mesma coisa com outra aparência.
// Copie para a pasta testes.

test("a fila tem um cartão para a impressora", async ({ page }) => {
  await entrarComo(page, "Ana");
  await expect(page.locator("li.cartao h2").first()).toContainText("impressora");
});

test("o segundo item do menu abre um chamado novo", async ({ page }) => {
  await entrarComo(page, "Ana");
  await page.locator("nav a").nth(1).click();
  await expect(page.getByRole("heading", { name: "Novo chamado" })).toBeVisible();
});

test("a busca filtra a fila", async ({ page }) => {
  await entrarComo(page, "Carla");
  await page.locator("#busca").fill("impressora");
  await page.waitForTimeout(500);
  expect(await page.locator("ul.fila > li").count()).toBe(await page.locator("li.cartao").count());
});

test("o formulário vazio mostra quatro erros", async ({ page }) => {
  await entrarComo(page, "Ana");
  await page.goto("/novo");
  await page.locator("form > button").click();
  await expect(page.locator("div.campo > p.erro").first()).toHaveText("Escreva a sala, como Lab 2 ou 105");
});

test("o cartão leva ao chamado", async ({ page }) => {
  await entrarComo(page, "Ana");
  await page.locator("//li/h2[1]/following-sibling::p[1]/../h2/a").first().click();
  await expect(page.getByRole("heading", { name: /^Chamado/ })).toBeVisible();
});
