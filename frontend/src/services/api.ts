const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export type ChatResponse = {
  answer?: string;
  sources?: string[];
};

export type StructuredUploadData = {
  filename?: string;
  file_path?: string;
  extension?: string;
  content_type?: string;
  category?: string;
  size_bytes?: number;
  is_text_extractable?: boolean;
  document_id?: number | null;
  text_length?: number;
  chunks_created?: number;
  text_preview?: string;
  chunks?: string[];
};

export async function uploadDocument(file: File) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/documents/upload`, {
    method: "POST",
    body: formData,
  });

  return parseResponse<{
    message?: string;
    structured_data?: StructuredUploadData;
  }>(response);
}

export async function askDocumentQuestion(question: string) {
  const response = await fetch(`${API_BASE_URL}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      question,
    }),
  });

  return parseResponse<ChatResponse>(response);
}

async function parseResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const text = await response.text();
    throw new Error(text || `Request failed with status ${response.status}`);
  }

  return response.json() as Promise<T>;
}