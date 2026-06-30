import { useState, useEffect, useCallback } from "react";
import { useAppContext } from "../context/AppContext";
import { generateQRCode, getQRStatus, type QRCodeResponse, type SessionStatusResponse } from "../services/api";

export function QRCodeAuth() {
  const [qrData, setQrData] = useState<QRCodeResponse | null>(null);
  const [status, setStatus] = useState<string>("Generating QR code...");
  const [error, setError] = useState<string | null>(null);
  const { setAuthUser } = useAppContext();

  const generateNewQR = useCallback(async () => {
    try {
      setError(null);
      setStatus("Generating QR code...");
      const response = await generateQRCode();
      setQrData(response);
      setStatus("Scan QR code with Telegram bot");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to generate QR code");
      setStatus("Error generating QR code");
    }
  }, []);

  useEffect(() => {
    generateNewQR();
  }, [generateNewQR]);

  useEffect(() => {
    if (!qrData) return;

    const pollInterval = setInterval(async () => {
      try {
        const sessionStatus: SessionStatusResponse = await getQRStatus(qrData.session_id);
        
        if (sessionStatus.is_verified) {
          setStatus("✅ Authentication successful!");
          clearInterval(pollInterval);
          
          // Store auth user
          setAuthUser({
            user_id: 0, // Will be updated when we get the token
            telegram_username: sessionStatus.telegram_username,
            access_token: "", // Will be updated
          });
        } else if (sessionStatus.is_expired) {
          setStatus("❌ Session expired. Please try again.");
          clearInterval(pollInterval);
        }
      } catch (err) {
        console.error("Error polling QR status:", err);
      }
    }, 2000);

    return () => clearInterval(pollInterval);
  }, [qrData, setAuthUser]);

  const handleRefresh = () => {
    generateNewQR();
  };

  return (
    <div className="qr-auth-container">
      <div className="qr-auth-card">
        <h2>🔐 Telegram Authentication</h2>
        <p className="qr-auth-description">
          Scan this QR code with your Telegram bot to authenticate
        </p>

        {error && (
          <div className="qr-error">
            <p>{error}</p>
          </div>
        )}

        {qrData ? (
          <div className="qr-code-wrapper">
            <img
              src={qrData.qr_code_data}
              alt="Authentication QR Code"
              className="qr-code-image"
            />
            <p className="qr-status">{status}</p>
            <p className="qr-expiry">
              Expires in: {Math.floor(qrData.expires_in / 60)} minutes
            </p>
          </div>
        ) : (
          <div className="qr-loading">
            <p>{status}</p>
          </div>
        )}

        <div className="qr-instructions">
          <h3>How to authenticate:</h3>
          <ol>
            <li>Open Telegram and search for <strong>@project_70083_bot_1478f2b46b56ed9806ab19049781aa22</strong></li>
            <li>Send <code>/start</code> to the bot</li>
            <li>Scan the QR code above with any QR scanner</li>
            <li>Click the authentication button in Telegram</li>
            <li>You'll be logged in automatically</li>
          </ol>
        </div>

        <button onClick={handleRefresh} className="qr-refresh-button">
          🔄 Generate New QR Code
        </button>
      </div>
    </div>
  );
}