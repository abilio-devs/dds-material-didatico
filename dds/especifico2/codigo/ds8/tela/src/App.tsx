import { useEffect, useState } from "react";
import { NavLink } from "react-router";
import { quemSou, sair, SemSessao } from "./api";
import Entrar from "./Entrar";
import type { Eu } from "./esquemas";
import Rotas from "./Rotas";
import { ContextoDaSessao } from "./sessao";

type Acesso =
  | { fase: "conferindo" }
  | { fase: "falhou"; mensagem: string }
  | { fase: "fora" }
  | { fase: "dentro"; eu: Eu; entradas: number; sessaoAcabou: boolean };

const PAPEIS: Record<Eu["papel"], string> = { SOLICITANTE: "solicitante", TECNICO: "equipe técnica" };

export default function App() {
  const [acesso, setAcesso] = useState<Acesso>({ fase: "conferindo" });

  async function conferir() {
    try {
      const eu = await quemSou();
      setAcesso((atual) => ({
        fase: "dentro", eu, entradas: atual.fase === "dentro" ? atual.entradas + 1 : 1, sessaoAcabou: false,
      }));
    } catch (erro) {
      setAcesso(erro instanceof SemSessao
        ? { fase: "fora" }
        : { fase: "falhou", mensagem: (erro as Error).message });
    }
  }

  useEffect(() => {
    conferir();
  }, []);

  async function despedir() {
    try {
      await sair();
    } finally {
      await conferir();
    }
  }

  const dentro = acesso.fase === "dentro" && !acesso.sessaoAcabou;
  return (
    <>
      <header className="topo">
        <p className="marca">Help Desk 2.0</p>
        {dentro && (
          <nav aria-label="Principal">
            <NavLink to="/" end>Fila</NavLink>
            <NavLink to="/novo">Novo chamado</NavLink>
          </nav>
        )}
        {dentro && (
          <p>{acesso.eu.nome}, {PAPEIS[acesso.eu.papel]} <button onClick={despedir}>Sair</button></p>
        )}
      </header>
      <main>
        {acesso.fase === "conferindo" && <p role="status">Conferindo quem é você…</p>}
        {acesso.fase === "falhou" && (
          <div role="alert">
            <p className="erro">{acesso.mensagem}</p>
            <button onClick={conferir}>Tentar de novo</button>
          </div>
        )}
        {acesso.fase === "fora" && <Entrar aoEntrar={conferir} />}
        {acesso.fase === "dentro" && (
          <>
            {acesso.sessaoAcabou && (
              <Entrar aviso="A sua sessão acabou. Entre de novo: o que você escreveu está guardado."
                aoEntrar={conferir} />
            )}
            <div hidden={acesso.sessaoAcabou}>
              <ContextoDaSessao key={acesso.eu.usuario} value={{
                eu: acesso.eu,
                entradas: acesso.entradas,
                aoPerderSessao: () => setAcesso({ ...acesso, sessaoAcabou: true }),
              }}>
                <Rotas />
              </ContextoDaSessao>
            </div>
          </>
        )}
      </main>
    </>
  );
}
