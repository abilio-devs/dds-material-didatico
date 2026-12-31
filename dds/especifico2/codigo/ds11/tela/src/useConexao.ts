import { useSyncExternalStore } from "react";

function escutar(avisar: () => void) {
  window.addEventListener("online", avisar);
  window.addEventListener("offline", avisar);
  return () => {
    window.removeEventListener("online", avisar);
    window.removeEventListener("offline", avisar);
  };
}

/** Falso quando o aparelho sabe que está sem rede. Verdadeiro não garante que a internet funcione. */
export function useConexao(): boolean {
  return useSyncExternalStore(escutar, () => navigator.onLine);
}
