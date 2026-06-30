import { FileUp, Upload } from "lucide-react";
import { useMemo, useState } from "react";
import { useAppContext } from "../context/AppContext";
import { useAsyncAction } from "../hooks/useAsyncAction";
import { uploadDocument, type StructuredUploadData } from "../services/api";

type UploadPanelProps = {
  onStructuredData: (data: StructuredUploadData | null) => void;
};

export function UploadPanel({ onStructuredData }: UploadPanelProps) {
  const [file, setFile] = useState<File | null>(null);
  const { isBusy, setStatus } = useAppContext();
  const runAction = useAsyncAction();

  const fileLabel = useMemo(
    () => file?.name ?? "Choose a document, audio, video, or any file",
    [file]
  );

  async function submitUpload() {
    if (!file) {
      setStatus("Please select a file first.");
      return;
    }

    await runAction("Uploading and indexing document...", async () => {
      try {
        onStructuredData(null);
        const data = await uploadDocument(file);

        console.log("Upload Response:", data);

        if (data.structured_data) {
          onStructuredData(data.structured_data);
        }

        setStatus(data.message ?? "Document uploaded successfully.");
      } catch (error) {
        const message = error instanceof Error ? error.message : "Could not upload the document.";
        setStatus(`${message} Check that the FastAPI backend is running.`);
      }
    });
  }

  return (
    <section className="surface">
      <div className="section-title">
        <FileUp size={20} />
        <h3>Document Upload</h3>
      </div>

      <label className="file-drop" htmlFor="document">
        <Upload size={22} />
        <span>{fileLabel}</span>
      </label>

      <input
        id="document"
        className="sr-only"
        type="file"
        accept=".pdf,.txt,.pptx,image/*,audio/*,video/*"
        onChange={(event) => setFile(event.target.files?.[0] ?? null)}
      />

      <button
        className="primary-button"
        disabled={isBusy}
        onClick={submitUpload}
      >
        <FileUp size={17} />
        Upload
      </button>
    </section>
  );
}
