import { Brain, Database, Lock, WifiOff } from "lucide-react";
import type { ReactNode } from "react";
import { useAppContext } from "../context/AppContext";

type AppShellProps = {
  sidebar: ReactNode;
  children: ReactNode;
};

export function AppShell({ sidebar, children }: AppShellProps) {
  const { status, isBusy } = useAppContext();

  return (
    <main className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <span className="brand-icon" aria-hidden="true">
            <Brain size={28} />
          </span>
          <div>
            <h1>Second Brain AI</h1>
            <p>Personal knowledge assistant</p>
          </div>
        </div>

        {sidebar}

        <div className="trust-list" aria-label="Local-first highlights">
          <span>
            <WifiOff size={16} />
            Offline-first
          </span>
          <span>
            <Lock size={16} />
            Private files
          </span>
          <span>
            <Database size={16} />
            FAISS memory
          </span>
        </div>
      </aside>

      <section className="workspace">
        <header className="workspace-header">
          <div>
            <p className="eyebrow">RAG workspace</p>
            <h2>Upload, search, summarize, and chat with your documents.</h2>
          </div>
          <span className="status-pill">{isBusy ? "Working..." : status}</span>
        </header>

        {children}
      </section>
    </main>
  );
}
