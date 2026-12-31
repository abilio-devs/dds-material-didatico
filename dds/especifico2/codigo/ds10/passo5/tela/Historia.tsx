import { buscarHistorico } from "./api";
import Espera from "./Espera";
import { dataEHora, PASSOS } from "./regras";
import { useCarga } from "./useCarga";

type Props = { numero: number };

/** O que aconteceu com o chamado, do começo até agora. */
export default function Historia({ numero }: Props) {
  const { carga, buscarDeNovo } = useCarga(() => buscarHistorico(numero), `história ${numero}`);
  return (
    <section aria-labelledby="historia">
      <h2 id="historia">O que aconteceu</h2>
      <Espera carga={carga} buscando="Buscando a história…" aoTentar={buscarDeNovo}>
        {(passos) => passos.length === 0
          ? <p>Este chamado é de antes do histórico.</p>
          : (
            <ol>
              {passos.map(({ acao, quando }) => <li key={acao}>{dataEHora(quando)}: {PASSOS[acao]}</li>)}
            </ol>
          )}
      </Espera>
    </section>
  );
}
