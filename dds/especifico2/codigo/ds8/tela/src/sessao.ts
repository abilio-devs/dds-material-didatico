import { createContext, useContext } from "react";
import type { Eu } from "./esquemas";

type Sessao = {
  eu: Eu;
  /** Sobe cada vez que a pessoa entra. Quem busca dados usa para buscar de novo. */
  entradas: number;
  aoPerderSessao: () => void;
};

export const ContextoDaSessao = createContext<Sessao | null>(null);

/** Quem está usando o sistema. Só funciona dentro da área de quem entrou. */
export function useSessao(): Sessao {
  const sessao = useContext(ContextoDaSessao);
  if (sessao === null) {
    throw new Error("useSessao foi chamado fora do ContextoDaSessao");
  }
  return sessao;
}
