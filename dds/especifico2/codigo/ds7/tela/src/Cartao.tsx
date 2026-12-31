import { emPalavras } from "./regras";
import Selo from "./Selo";
import type { Chamado } from "./tipos";

export type Acao = "assumir" | "resolver";

type Props = { chamado: Chamado; aoMudar?: (acao: Acao) => void };

export default function Cartao({ chamado, aoMudar }: Props) {
  return (
    <li className={chamado.atrasado ? "cartao atrasado" : "cartao"}>
      <h3>#{chamado.numero} {chamado.problema}</h3>
      <p>{chamado.sala} · <Selo prioridade={chamado.prioridade} /></p>
      {chamado.abertoPor && <p>Aberto por {chamado.abertoPor}</p>}
      {chamado.atendidoPor && <p>Com {chamado.atendidoPor}</p>}
      <p className="situacao">{emPalavras(chamado)}</p>
      {aoMudar && chamado.situacao === "ABERTO" && (
        <button onClick={() => aoMudar("assumir")}>Assumir o #{chamado.numero}</button>
      )}
      {aoMudar && chamado.situacao === "EM_ATENDIMENTO" && (
        <button onClick={() => aoMudar("resolver")}>Marcar o #{chamado.numero} como resolvido</button>
      )}
    </li>
  );
}
