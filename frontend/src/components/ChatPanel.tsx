import { MessageSquareText, Send } from "lucide-react";
import { useState } from "react";
import { useAppContext } from "../context/AppContext";
import { useAsyncAction } from "../hooks/useAsyncAction";
import { askDocumentQuestion } from "../services/api";
import { formatSources } from "../utils/formatters";

type ChatPanelProps = {
  onAnswer: (answer: string) => void;
  documentId?: number | null;
};

export function ChatPanel({ onAnswer, documentId }: ChatPanelProps) {
  const [question, setQuestion] = useState("");
  const { isBusy, language, setStatus } = useAppContext();
  const runAction = useAsyncAction();

  async function submitQuestion() {
    if (!question.trim()) {
      setStatus("Please enter a question.");
      return;
    }

    if (!documentId) {
      setStatus("Please upload a document before asking questions.");
      return;
    }

    await runAction("Retrieving context and generating an answer...", async () => {
      try {
        const data = await askDocumentQuestion(question, documentId, language);
        onAnswer(`${data.answer ?? "No answer returned."}${formatSources(data.sources)}`);
        setStatus("Answer generated.");
      } catch {
        setStatus("Could not reach the chat endpoint yet.");
      }
    });
  }

  return (
    <section className="surface">
      <div className="section-title">
        <MessageSquareText size={20} />
        <h3>AI Chat</h3>
      </div>
      <textarea
        value={question}
        onChange={(event) => setQuestion(event.target.value)}
        placeholder="Summarize my machine learning notes..."
        rows={6}
      />
      <button className="primary-button" disabled={isBusy} onClick={submitQuestion}>
        <Send size={17} />
        Ask Second Brain
      </button>
    </section>
  );
}
