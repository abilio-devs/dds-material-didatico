import { useState } from "react";

type Pontos = { casa: number; visita: number };

/** O placar de um set de vôlei. Tem três defeitos. */
export default function Placar() {
  const [pontos, setPontos] = useState<Pontos>({ casa: 0, visita: 0 });
  const [frente] = useState(quemEstaNaFrente(pontos));

  function marcar(time: keyof Pontos) {
    pontos[time] = pontos[time] + 1;
    setPontos(pontos);
  }

  return (
    <section>
      <p role="status">{pontos.casa} x {pontos.visita}</p>
      <p>{frente}</p>
      <button onClick={() => marcar("casa")}>Ponto da casa</button>
      <button onClick={() => marcar("visita")}>Ponto da visita</button>
      <button onClick={() => setPontos({ ...pontos, casa: 0 })}>Zerar</button>
    </section>
  );
}

function quemEstaNaFrente({ casa, visita }: Pontos): string {
  if (casa === visita) {
    return "Empate";
  }
  return casa > visita ? "A casa está na frente" : "A visita está na frente";
}
