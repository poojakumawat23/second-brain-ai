from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.services.auth_service import auth_service
from app.schemas.auth import QRCodeVerifyRequest, AuthToken

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


class QRCodeResponse(BaseModel):
    session_id: str
    qr_code_data: str
    expires_in: int


class SessionStatusResponse(BaseModel):
    session_id: str
    is_verified: bool
    is_expired: bool
    telegram_username: str | None = None


@router.post("/qr/generate", response_model=QRCodeResponse)
def generate_qr_code():
    """Generate a new QR code for authentication"""
    session = auth_service.create_qr_session()
    
    return QRCodeResponse(
        session_id=session.session_id,
        qr_code_data=session.qr_code_data,
        expires_in=300,  # 5 minutes in seconds
    )


@router.get("/qr/status/{session_id}", response_model=SessionStatusResponse)
def get_qr_status(session_id: str):
    """Check the status of a QR code session"""
    session = auth_service.get_session_status(session_id)
    
    if not session:
        return SessionStatusResponse(
            session_id=session_id,
            is_verified=False,
            is_expired=True,
        )
    
    return SessionStatusResponse(
        session_id=session_id,
        is_verified=session.is_verified,
        is_expired=False,
        telegram_username=session.telegram_username,
    )


@router.post("/qr/verify", response_model=AuthToken)
def verify_qr_code(verify_request: QRCodeVerifyRequest):
    """Verify QR code scan from Telegram bot"""
    auth_token = auth_service.verify_qr_code(verify_request)
    
    if not auth_token:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired session. Please try again."
        )
    
    return auth_token


@router.get("/validate/{token}")
def validate_token(token: str):
    """Validate an authentication token"""
    auth_token = auth_service.validate_token(token)
    
    if not auth_token:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )
    
    return {
        "valid": True,
        "user_id": auth_token.user_id,
        "telegram_username": auth_token.telegram_username,
    }