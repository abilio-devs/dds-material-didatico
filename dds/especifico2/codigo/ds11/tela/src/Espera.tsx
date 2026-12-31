import type { ReactNode } from "react";
import type { Carga } from "./useCarga";

const hora = (quando: Date) => quando.toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" });

type Props<T> = {
  carga: Carga<T>;
  buscando: string;
  aoTentar: () => void;
  children: (dados: T) => ReactNode;
};

/** Mostra a espera e a falha do mesmo jeito em todas as telas. O resto é com a tela. */
export default function Espera<T>({ carga, buscando, aoTentar, children }: Props<T>) {
  switch (carga.fase) {
    case "carregando":
      return <p role="status">{buscando}</p>;
    case "falhou":
      return (
        <div role="alert">
          <p className="erro">{carga.mensagem}</p>
          <button onClick={aoTentar}>Tentar de novo</button>
        </div>
      );
    case "pronto":
      return (
        <>
          {carga.aviso && (
            <p className="aviso" role="status">{carga.aviso} O que você vê é de {hora(carga.quando)}.</p>
          )}
          {children(carga.dados)}
        </>
      );
  }
}
