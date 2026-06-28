const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

export type ChatResponse = {
  answer?: string;
  sources?: string[];
};

export type SearchResult = {
  source?: string;
  content?: string;
};

export async function uploadDocument(file: File) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/documents/upload`, {
    method: "POST",
    body: formData
  });

  return parseResponse<{ message?: string; filename?: string }>(response);
}

export async function askDocumentQuestion(question: string) {
  const response = await fetch(`${API_BASE_URL}/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question })
  });

  return parseResponse<ChatResponse>(response);
}

export async function searchKnowledgeBase(query: string) {
  const response = await fetch(`${API_BASE_URL}/search?query=${encodeURIComponent(query)}`);

  return parseResponse<{ results?: SearchResult[] }>(response);
}

export async function generateSummary(filename: string) {
  const response = await fetch(`${API_BASE_URL}/summary`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ filename })
  });

  return parseResponse<{ summary?: string }>(response);
}

async function parseResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }

  return response.json() as Promise<T>;
}
