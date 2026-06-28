import { useState } from "react";
import { AppShell } from "../components/AppShell";
import { ChatPanel } from "../components/ChatPanel";
import { ResultPanel } from "../components/ResultPanel";
import { UploadPanel } from "../components/UploadPanel";

const starterMessage =
  "Upload a file to see structured data here. Then ask the AI chatbot questions about uploaded PDF, TXT, or PPTX content.";

export function Dashboard() {
  const [result, setResult] = useState(starterMessage);

  return (
    <AppShell
      sidebar={
        <UploadPanel onStructuredData={setResult} />
      }
    >
      <ChatPanel onAnswer={setResult} />
      <ResultPanel content={result} />
    </AppShell>
  );
}
