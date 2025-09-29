from typing import Optional
from pydantic import BaseModel


class Token(BaseModel):
    """Schema para token de autenticación"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenData(BaseModel):
    """Schema para datos del token"""
    email: Optional[str] = None
    user_id: Optional[int] = None
    rol: Optional[str] = None


class LoginRequest(BaseModel):
    """Schema para solicitud de login"""
    email: str
    password: str


class MessageResponse(BaseModel):
    """Schema para respuestas simples con mensaje"""
    message: str
    success: bool = True


class ErrorResponse(BaseModel):
    """Schema para respuestas de error"""
    detail: str
    error_code: Optional[str] = None