import { defineConfig } from "@playwright/test";

// Que versão do treino ligar: rc1 ou rc2. Uso no Git Bash: VERSAO=rc2 npm run robo
const VERSAO = process.env.VERSAO ?? "rc1";
// Para testar outro endereço, já ligado: ALVO=http://127.0.0.1:5173 npm run robo
const ALVO = process.env.ALVO;

export default defineConfig({
  testDir: "./testes",
  timeout: 15_000,
  expect: { timeout: 3_000 },
  retries: 0,
  reporter: [["list"], ["html", { open: "never" }]],
  use: {
    baseURL: ALVO ?? "http://127.0.0.1:8095",
    channel: "msedge",               // o navegador que já está no computador
    locale: "pt-BR",
    timezoneId: "America/Sao_Paulo",
    screenshot: "only-on-failure",
    trace: "retain-on-failure",
  },
  webServer: ALVO ? undefined : {
    command: `node ../treino5/ligar.mjs ${VERSAO}`,
    url: "http://127.0.0.1:8095",
    reuseExistingServer: false,
  },
});
