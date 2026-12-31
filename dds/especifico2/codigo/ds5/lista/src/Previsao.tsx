import { useEffect, useState } from "react";

type Previsao = { cidade: string; minima: number; maxima: number };

/** A previsão do tempo de amanhã. Funciona num dia bom. Tem três defeitos. */
export default function Previsao({ cidade }: { cidade: string }) {
  const [previsao, setPrevisao] = useState<Previsao | null>(null);
  const [buscando, setBuscando] = useState(true);
  const [falha, setFalha] = useState("");

  useEffect(() => {
    async function buscar() {
      try {
        const resposta = await fetch(`/api/previsao?cidade=${cidade}`);
        setPrevisao(await resposta.json());
        setBuscando(false);
      } catch {
        setFalha("Não consegui buscar a previsão.");
      }
    }
    buscar();
  }, [cidade]);

  return (
    <section>
      <h2>Amanhã em {cidade}</h2>
      {buscando && <p role="status">Buscando…</p>}
      {falha && <p role="alert">{falha}</p>}
      {previsao && <p>De {previsao.minima} a {previsao.maxima} graus</p>}
    </section>
  );
}
