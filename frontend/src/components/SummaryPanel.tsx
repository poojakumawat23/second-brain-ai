import { FileText } from "lucide-react";
import { useState } from "react";
import { useAppContext } from "../context/AppContext";
import { useAsyncAction } from "../hooks/useAsyncAction";
import { generateSummary } from "../services/api";

type SummaryPanelProps = {
  onSummary: (summary: string) => void;
};

export function SummaryPanel({ onSummary }: SummaryPanelProps) {
  const [filename, setFilename] = useState("");
  const { isBusy, setStatus } = useAppContext();
  const runAction = useAsyncAction();

  async function submitSummary() {
    if (!filename.trim()) {
      setStatus("Please enter a filename to summarize.");
      return;
    }

    await runAction("Generating summary...", async () => {
      try {
        const data = await generateSummary(filename);
        onSummary(data.summary ?? "No summary returned.");
        setStatus("Summary generated.");
      } catch {
        setStatus("Could not reach the summary endpoint yet.");
      }
    });
  }

  return (
    <section className="surface">
      <div className="section-title">
        <FileText size={20} />
        <h3>AI Summary</h3>
      </div>
      <input
        value={filename}
        onChange={(event) => setFilename(event.target.value)}
        placeholder="chapter1.pdf"
      />
      <button className="secondary-button" disabled={isBusy} onClick={submitSummary}>
        <FileText size={17} />
        Summarize
      </button>
    </section>
  );
}
