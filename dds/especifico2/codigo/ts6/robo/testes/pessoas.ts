import { expect, type Page } from "@playwright/test";

/** Contas inventadas, que só existem no treino. Senha de verdade nunca entra num teste. */
const SENHAS = { Ana: "bolo de milho quente", Bruno: "bolo de milho quente", Carla: "chuva fina no telhado" };

export type Pessoa = keyof typeof SENHAS;

export async function entrarComo(page: Page, pessoa: Pessoa) {
  throw new Error("escreva o entrarComo, no Passo 4");
}

/** Um texto que nenhum outro teste usou, para achar o seu chamado no meio dos outros. */
export function unico(texto: string): string {
  return `${texto} ${crypto.randomUUID().slice(0, 8)}`;
}

/** Vai ao formulário, preenche e manda. Quem chama confere o que aconteceu. */
export async function abrirChamado(page: Page, problema: string) {
  throw new Error("escreva o abrirChamado, no Passo 5");
}
