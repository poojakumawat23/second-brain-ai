const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export type ChatResponse = {
  answer?: string;
  sources?: string[];
};

export type QRCodeResponse = {
  session_id: string;
  qr_code_data: string;
  expires_in: number;
};

export type SessionStatusResponse = {
  session_id: string;
  is_verified: boolean;
  is_expired: boolean;
  telegram_username: string | null;
};

export type AuthTokenResponse = {
  access_token: string;
  token_type: string;
  user_id: number;
  telegram_username: string | null;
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
  processing_status?: "Success" | "Stored" | "Error";
  processing_message?: string;
};

export type UploadResponse = {
  status?: "Success" | "Stored" | "Error";
  message?: string;
  structured_data?: StructuredUploadData;
  supported_text_formats?: string[];
};

export async function uploadDocument(file: File) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/documents/upload`, {
    method: "POST",
    body: formData,
  });

  return parseResponse<UploadResponse>(response);
}

export async function askDocumentQuestion(
  question: string,
  documentId?: number | null,
  language = "English"
) {
  const response = await fetch(`${API_BASE_URL}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      question,
      document_id: documentId ?? null,
      language,
    }),
  });

  return parseResponse<ChatResponse>(response);
}

async function parseResponse<T>(response: Response): Promise<T> {
  const data = await response.json().catch(() => null);

  if (!response.ok) {
    const message =
      data && typeof data === "object" && "detail" in data
        ? String(data.detail)
        : `Request failed with status ${response.status}`;
    throw new Error(message);
  }

  return data as T;
}

export async function generateQRCode(): Promise<QRCodeResponse> {
  const response = await fetch(`${API_BASE_URL}/auth/qr/generate`, {
    method: "POST",
  });

  return parseResponse<QRCodeResponse>(response);
}

export async function getQRStatus(sessionId: string): Promise<SessionStatusResponse> {
  const response = await fetch(`${API_BASE_URL}/auth/qr/status/${sessionId}`);

  return parseResponse<SessionStatusResponse>(response);
}

export async function verifyQRCode(
  sessionId: string,
  telegramUserId: number,
  telegramUsername: string
): Promise<AuthTokenResponse> {
  const response = await fetch(`${API_BASE_URL}/auth/qr/verify`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      session_id: sessionId,
      telegram_user_id: telegramUserId,
      telegram_username: telegramUsername,
    }),
  });

  return parseResponse<AuthTokenResponse>(response);
}
