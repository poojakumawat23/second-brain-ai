import { FileText, Database, Layers, CheckCircle2, AlertCircle, FileDigit } from "lucide-react";
import { type StructuredUploadData } from "../services/api";

type StructuredDataPanelProps = {
  data: StructuredUploadData | null;
};

export function StructuredDataPanel({ data }: StructuredDataPanelProps) {
  if (!data) {
    return (
      <section className="surface structured-data-panel">
        <div className="section-title">
          <Database size={20} />
          <h3>Structured Document Data</h3>
        </div>
        <div className="placeholder-container">
          <FileDigit size={48} className="placeholder-icon" />
          <p className="placeholder-text">
            No document loaded. Upload a document in the sidebar to extract text, preview structure metadata, and index content.
          </p>
        </div>
      </section>
    );
  }

  const fileSizeKB = data.size_bytes ? (data.size_bytes / 1024).toFixed(1) : "0";
  const isIndexed = Boolean(data.is_text_extractable && data.text_length && data.chunks_created);

  return (
    <section className="surface structured-data-panel" aria-live="polite">
      <div className="section-title">
        <Database size={20} className="text-primary" />
        <h3>Structured Document Data</h3>
      </div>
      
      <div className="metadata-grid">
        <div className="metadata-card">
          <span className="metadata-label">Filename</span>
          <span className="metadata-value file-name-value" title={data.filename}>
            <FileText size={14} /> {data.filename}
          </span>
        </div>
        
        <div className="metadata-card">
          <span className="metadata-label">Size / Type</span>
          <span className="metadata-value">{fileSizeKB} KB ({data.extension})</span>
        </div>

        <div className="metadata-card">
          <span className="metadata-label">Extracted Characters</span>
          <span className="metadata-value">{data.text_length?.toLocaleString() ?? 0} chars</span>
        </div>

        <div className="metadata-card">
          <span className="metadata-label">FAISS Chunks</span>
          <span className="metadata-value flex-align-center">
            <Layers size={14} /> {data.chunks_created ?? 0} Chunks
          </span>
        </div>
      </div>

      <div className="extraction-status">
        {isIndexed ? (
          <div className="status-success">
            <CheckCircle2 size={16} />
            <span>{data.processing_message ?? "Text indexed in SQLite and FAISS"}</span>
          </div>
        ) : (
          <div className="status-warning">
            <AlertCircle size={16} />
            <span>{data.processing_message ?? "No text extracted (unsupported or binary file)"}</span>
          </div>
        )}
      </div>

      {data.text_preview && (
        <div className="preview-container">
          <h4>Extracted Text Preview</h4>
          <div className="preview-box">
            {data.text_preview}
          </div>
        </div>
      )}
    </section>
  );
}
