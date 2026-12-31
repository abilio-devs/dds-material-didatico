import { expect, test } from "@playwright/test";

test("a página pede para entrar", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Entrar" })).toBeVisible();
});
