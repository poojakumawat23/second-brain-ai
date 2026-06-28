import { Brain, Database, Lock } from "lucide-react";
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
            <Database size={16} />
            Structured upload
          </span>
          <span>
            <Lock size={16} />
            Private files
          </span>
          <span>
            <Brain size={16} />
            AI chatbot
          </span>
        </div>
      </aside>

      <section className="workspace">
        <header className="workspace-header">
          <div>
            <p className="eyebrow">AI workspace</p>
            <h2>Upload any file, review structured data, and ask questions.</h2>
          </div>
          <span className="status-pill">{isBusy ? "Working..." : status}</span>
        </header>

        {children}
      </section>
    </main>
  );
}
