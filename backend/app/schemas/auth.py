from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class QRCodeSession(BaseModel):
    session_id: str
    qr_code_data: str
    created_at: datetime
    expires_at: datetime
    is_verified: bool = False
    telegram_user_id: Optional[int] = None
    telegram_username: Optional[str] = None


class QRCodeRequest(BaseModel):
    session_id: str


class QRCodeVerifyRequest(BaseModel):
    session_id: str
    telegram_user_id: int
    telegram_username: str


class AuthToken(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    telegram_username: Optional[str] = None