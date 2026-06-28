import { useState } from "react";
import { AppShell } from "../components/AppShell";
import { ChatPanel } from "../components/ChatPanel";
import { FeatureGrid } from "../components/FeatureGrid";
import { ResultPanel } from "../components/ResultPanel";
import { SearchPanel } from "../components/SearchPanel";
import { StatsPanel } from "../components/StatsPanel";
import { SummaryPanel } from "../components/SummaryPanel";
import { UploadPanel } from "../components/UploadPanel";

const starterMessage =
  "Upload a document, ask a question, or run semantic search. Results from your FastAPI RAG backend will appear here.";

export function Dashboard() {
  const [result, setResult] = useState(starterMessage);

  return (
    <AppShell
      sidebar={
        <>
          <UploadPanel />
          <SearchPanel onResults={setResult} />
          <SummaryPanel onSummary={setResult} />
        </>
      }
    >
      <StatsPanel />
      <ChatPanel onAnswer={setResult} />
      <ResultPanel content={result} />
      <FeatureGrid />
    </AppShell>
  );
}
