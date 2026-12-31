import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

export default defineConfig({
  plugins: [react()],
  // Só aceita pedidos deste computador. O que começa com /api vai para o Spring.
  server: {
    host: "127.0.0.1",
    port: 5173,
    strictPort: true,
    proxy: { "/api": process.env.API ?? "http://127.0.0.1:8080" },
  },
  test: { environment: "jsdom", globals: true, setupFiles: "./src/preparar-testes.ts" },
});
