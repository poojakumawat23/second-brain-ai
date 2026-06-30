import { useState } from "react";
import { AppShell } from "../components/AppShell";
import { ChatPanel } from "../components/ChatPanel";
import { ResultPanel } from "../components/ResultPanel";
import { UploadPanel } from "../components/UploadPanel";
import { StructuredDataPanel } from "../components/StructuredDataPanel";
import { QRCodeAuth } from "../components/QRCodeAuth";
import { useAppContext } from "../context/AppContext";
import { type StructuredUploadData } from "../services/api";

export function Dashboard() {
  const [structuredData, setStructuredData] = useState<StructuredUploadData | null>(null);
  const [chatAnswer, setChatAnswer] = useState<string>("");
  const { authUser } = useAppContext();
  const handleStructuredData = (data: StructuredUploadData | null) => {
    setStructuredData(data);
    setChatAnswer("");
  };

  // If user is not authenticated, show QR code authentication
  if (!authUser) {
    return <QRCodeAuth />;
  }

  return (
    <AppShell
      sidebar={
        <UploadPanel onStructuredData={handleStructuredData} />
      }
    >
      <div className="workspace-layout">
        <div className="workspace-column main-chat-column">
          <ChatPanel onAnswer={setChatAnswer} documentId={structuredData?.document_id} />
          {chatAnswer && <ResultPanel content={chatAnswer} />}
        </div>
        <div className="workspace-column metadata-column">
          <StructuredDataPanel data={structuredData} />
        </div>
      </div>
    </AppShell>
  );
}
