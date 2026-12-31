import type { ReactNode } from "react";
import type { Carga } from "./useCarga";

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
      return children(carga.dados);
  }
}
