import { useState } from "react";

type Props = { titulo: string };

/** Manda o endereço desta tela. No celular, abre a lista de aplicativos; onde não houver, copia. */
export default function Compartilhar({ titulo }: Props) {
  const [aviso, setAviso] = useState("");

  async function compartilhar() {
    const url = window.location.href;
    try {
      if ("share" in navigator) {
        await navigator.share({ title: titulo, url });
      } else {
        await window.navigator.clipboard.writeText(url);
        setAviso("Link copiado.");
      }
    } catch (erro) {
      // Desistir de compartilhar também chega aqui, e não é uma falha.
      setAviso((erro as Error).name === "AbortError" ? "" : `Copie o endereço: ${url}`);
    }
  }

  return (
    <p>
      <button className="discreto" onClick={compartilhar}>Mandar o link</button> <span role="status">{aviso}</span>
    </p>
  );
}
