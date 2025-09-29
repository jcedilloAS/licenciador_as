from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from .base import BaseSchema, BaseInDB


class UsuarioBase(BaseSchema):
    """Schema base para Usuario"""
    email: EmailStr
    nombre: str = Field(..., min_length=1, max_length=100)
    apellido: Optional[str] = Field(None, max_length=100)
    activo: bool = True
    rol: str = Field(default="usuario", pattern="^(admin|usuario|cliente)$")
    telefono: Optional[str] = Field(None, max_length=20)
    empresa: Optional[str] = Field(None, max_length=100)


class UsuarioCreate(UsuarioBase):
    """Schema para crear un usuario"""
    password: str = Field(..., min_length=8, max_length=100)


class UsuarioUpdate(BaseSchema):
    """Schema para actualizar un usuario"""
    email: Optional[EmailStr] = None
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    apellido: Optional[str] = Field(None, max_length=100)
    activo: Optional[bool] = None
    rol: Optional[str] = Field(None, pattern="^(admin|usuario|cliente)$")
    telefono: Optional[str] = Field(None, max_length=20)
    empresa: Optional[str] = Field(None, max_length=100)


class UsuarioUpdatePassword(BaseSchema):
    """Schema para actualizar contraseña"""
    current_password: str
    new_password: str = Field(..., min_length=8, max_length=100)


class Usuario(UsuarioBase, BaseInDB):
    """Schema de respuesta para Usuario"""
    pass


class UsuarioInDB(Usuario):
    """Schema para Usuario en base de datos (incluye hash de contraseña)"""
    password_hash: str