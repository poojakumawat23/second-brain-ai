import secrets
import uuid
from datetime import datetime, timedelta
from typing import Optional, Dict
import qrcode
import io
import base64
from app.schemas.auth import QRCodeSession, QRCodeVerifyRequest, AuthToken


class AuthService:
    def __init__(self):
        self.active_sessions: Dict[str, QRCodeSession] = {}
        self.session_timeout_minutes = 5
        self.verified_tokens: Dict[str, AuthToken] = {}

    def generate_session_id(self) -> str:
        return str(uuid.uuid4())

    def generate_qr_code(self, session_id: str) -> str:
        """Generate QR code as base64 encoded image"""
        # Create QR code data - this will be scanned by Telegram bot
        qr_data = f"second-brain-auth://verify?session_id={session_id}"
        
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_data)
        qr.make(fit=True)
        
        # Create image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Convert to base64
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        buffer.seek(0)
        qr_base64 = base64.b64encode(buffer.read()).decode('utf-8')
        
        return f"data:image/png;base64,{qr_base64}"

    def create_qr_session(self) -> QRCodeSession:
        """Create a new QR code authentication session"""
        session_id = self.generate_session_id()
        qr_code_data = self.generate_qr_code(session_id)
        
        now = datetime.utcnow()
        expires_at = now + timedelta(minutes=self.session_timeout_minutes)
        
        session = QRCodeSession(
            session_id=session_id,
            qr_code_data=qr_code_data,
            created_at=now,
            expires_at=expires_at,
            is_verified=False,
        )
        
        self.active_sessions[session_id] = session
        return session

    def verify_qr_code(self, verify_request: QRCodeVerifyRequest) -> Optional[AuthToken]:
        """Verify QR code scan and generate auth token"""
        session = self.active_sessions.get(verify_request.session_id)
        
        if not session:
            return None
        
        # Check if session expired
        if datetime.utcnow() > session.expires_at:
            del self.active_sessions[verify_request.session_id]
            return None
        
        # Check if already verified
        if session.is_verified:
            return None
        
        # Mark session as verified
        session.is_verified = True
        session.telegram_user_id = verify_request.telegram_user_id
        session.telegram_username = verify_request.telegram_username
        
        # Generate auth token
        token = secrets.token_urlsafe(32)
        auth_token = AuthToken(
            access_token=token,
            user_id=verify_request.telegram_user_id,
            telegram_username=verify_request.telegram_username,
        )
        
        self.verified_tokens[token] = auth_token
        
        # Clean up old sessions
        self._cleanup_expired_sessions()
        
        return auth_token

    def validate_token(self, token: str) -> Optional[AuthToken]:
        """Validate an auth token"""
        return self.verified_tokens.get(token)

    def get_session_status(self, session_id: str) -> Optional[QRCodeSession]:
        """Get current status of a QR session"""
        session = self.active_sessions.get(session_id)
        
        if not session:
            return None
        
        # Check if expired
        if datetime.utcnow() > session.expires_at:
            del self.active_sessions[session_id]
            return None
        
        return session

    def _cleanup_expired_sessions(self):
        """Remove expired sessions"""
        now = datetime.utcnow()
        expired_ids = [
            sid for sid, session in self.active_sessions.items()
            if now > session.expires_at
        ]
        for sid in expired_ids:
            del self.active_sessions[sid]


# Global auth service instance
auth_service = AuthService()