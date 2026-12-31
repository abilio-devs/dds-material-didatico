import { useState } from "react";
import { Link, Route, Routes, useParams, useSearchParams } from "react-router";

export type Trilha = { id: number; nome: string; nivel: "fácil" | "difícil"; km: number };

export const TRILHAS: Trilha[] = [
  { id: 1, nome: "Mirante", nivel: "fácil", km: 2 },
  { id: 2, nome: "Cachoeira", nivel: "difícil", km: 9 },
  { id: 3, nome: "Bosque", nivel: "fácil", km: 4 },
];

/** O guia de trilhas de um parque. Num passeio curto, funciona. Tem três defeitos. */
export default function Trilhas() {
  return (
    <Routes>
      <Route path="/" element={<Lista />} />
      <Route path="/trilhas/:id" element={<Detalhe />} />
    </Routes>
  );
}

function Lista() {
  const [parametros] = useSearchParams();
  const [nivel, setNivel] = useState(parametros.get("nivel") ?? "");
  const visiveis = TRILHAS.filter((trilha) => nivel === "" || trilha.nivel === nivel);

  return (
    <>
      <label htmlFor="nivel">Nível</label>
      <select id="nivel" value={nivel} onChange={(evento) => setNivel(evento.target.value)}>
        <option value="">todos</option>
        <option>fácil</option>
        <option>difícil</option>
      </select>
      <ul>
        {visiveis.map((trilha) => (
          <li key={trilha.id}><Link to={`/trilhas/${trilha.id}`}>{trilha.nome}</Link></li>
        ))}
      </ul>
    </>
  );
}

function Detalhe() {
  const { id } = useParams();
  const [trilha] = useState(TRILHAS.find((uma) => uma.id === Number(id))!);
  const seguinte = TRILHAS[trilha.id % TRILHAS.length];

  return (
    <>
      <h1>{trilha.nome}</h1>
      <p>{trilha.km} km, {trilha.nivel}</p>
      <Link to={`/trilhas/${seguinte.id}`}>Próxima trilha</Link>
      <Link to="/">Todas</Link>
    </>
  );
}
