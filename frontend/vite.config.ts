import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    host: "127.0.0.1",
    port: 5173,
    strictPort: true,
    allowedHosts: ["s44biqq-tuf.tail20a727.ts.net"],
    proxy: {
      "/analyze": "http://127.0.0.1:8000",
      "/history": "http://127.0.0.1:8000",
      "/extract": "http://127.0.0.1:8000",
    },
  },
});