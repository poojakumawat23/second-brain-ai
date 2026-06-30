import { Brain, Database, Languages, Lock, Moon, Sun } from "lucide-react";
import type { ReactNode } from "react";
import { useAppContext, type AppLanguage } from "../context/AppContext";

type AppShellProps = {
  sidebar: ReactNode;
  children: ReactNode;
};

export function AppShell({ sidebar, children }: AppShellProps) {
  const { status, isBusy, theme, language, setTheme, setLanguage } = useAppContext();
  const languages: AppLanguage[] = ["English", "Hindi", "Telugu"];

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
          <div className="workspace-actions">
            <label className="language-select">
              <Languages size={16} />
              <select
                value={language}
                onChange={(event) => setLanguage(event.target.value as AppLanguage)}
                aria-label="Answer language"
              >
                {languages.map((item) => (
                  <option key={item} value={item}>
                    {item}
                  </option>
                ))}
              </select>
            </label>
            <button
              className="icon-button"
              type="button"
              onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
              aria-label="Toggle theme"
              title="Toggle theme"
            >
              {theme === "dark" ? <Sun size={17} /> : <Moon size={17} />}
            </button>
            <span className="status-pill">{isBusy ? "Working..." : status}</span>
          </div>
        </header>

        {children}
      </section>
    </main>
  );
}
