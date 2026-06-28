import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: "0.0.0.0",
    proxy: {
      "/documents": "http://localhost:8000",
      "/chat": "http://localhost:8000",
      "/search": "http://localhost:8000",
      "/summary": "http://localhost:8000",
      "/quiz": "http://localhost:8000",
      "/flashcards": "http://localhost:8000",
      "/history": "http://localhost:8000"
    }
  }
});
