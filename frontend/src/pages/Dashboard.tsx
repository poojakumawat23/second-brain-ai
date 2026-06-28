import { useState } from "react";
import { AppShell } from "../components/AppShell";
import { ChatPanel } from "../components/ChatPanel";
import { ResultPanel } from "../components/ResultPanel";
import { UploadPanel } from "../components/UploadPanel";
import { StructuredDataPanel } from "../components/StructuredDataPanel";
import { type StructuredUploadData } from "../services/api";

export function Dashboard() {
  const [structuredData, setStructuredData] = useState<StructuredUploadData | null>(null);
  const [chatAnswer, setChatAnswer] = useState<string>("");

  return (
    <AppShell
      sidebar={
        <UploadPanel onStructuredData={setStructuredData} />
      }
    >
      <div className="workspace-layout">
        <div className="workspace-column main-chat-column">
          <ChatPanel onAnswer={setChatAnswer} />
          {chatAnswer && <ResultPanel content={chatAnswer} />}
        </div>
        <div className="workspace-column metadata-column">
          <StructuredDataPanel data={structuredData} />
        </div>
      </div>
    </AppShell>
  );
}
