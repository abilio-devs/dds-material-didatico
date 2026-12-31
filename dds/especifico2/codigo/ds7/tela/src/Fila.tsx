import { useState } from "react";
import Cartao, { type Acao } from "./Cartao";
import { emAberto, filtrar, ordenar, resumir } from "./regras";
import type { Chamado } from "./tipos";

type Props = { chamados: Chamado[]; aoMudar?: (numero: number, acao: Acao) => void };

export default function Fila({ chamados, aoMudar }: Props) {
  const [busca, setBusca] = useState("");
  const visiveis = ordenar(filtrar(chamados.filter(emAberto), busca));

  return (
    <section aria-labelledby="titulo-fila">
      <h2 id="titulo-fila">Fila de chamados</h2>
      <div className="campo">
        <label htmlFor="busca">Buscar por sala ou problema</label>
        <input id="busca" type="text" value={busca} onChange={(evento) => setBusca(evento.target.value)} />
      </div>
      <p role="status">{visiveis.length > 0 ? resumir(visiveis) : "Nenhum chamado para mostrar."}</p>
      <ul className="fila">
        {visiveis.map((chamado) => (
          <Cartao key={chamado.numero} chamado={chamado}
            aoMudar={aoMudar && ((acao) => aoMudar(chamado.numero, acao))} />
        ))}
      </ul>
    </section>
  );
}
