from typing import Optional, List, TYPE_CHECKING
from pydantic import Field, EmailStr
from .base import BaseSchema, BaseInDB

if TYPE_CHECKING:
    from .licencia import Licencia


class ClienteBase(BaseSchema):
    """Schema base para Cliente"""
    nombre: str = Field(..., min_length=1, max_length=200)
    nit: Optional[str] = Field(None, max_length=50)
    contacto_email: Optional[EmailStr] = None
    contacto_telefono: Optional[str] = Field(None, max_length=20)
    contacto_persona: Optional[str] = Field(None, max_length=100)
    direccion: Optional[str] = None
    pais: str = Field(default="Guatemala", max_length=50)
    activo: bool = True
    notas: Optional[str] = None


class ClienteCreate(ClienteBase):
    """Schema para crear un cliente"""
    pass


class ClienteUpdate(BaseSchema):
    """Schema para actualizar un cliente"""
    nombre: Optional[str] = Field(None, min_length=1, max_length=200)
    nit: Optional[str] = Field(None, max_length=50)
    contacto_email: Optional[EmailStr] = None
    contacto_telefono: Optional[str] = Field(None, max_length=20)
    contacto_persona: Optional[str] = Field(None, max_length=100)
    direccion: Optional[str] = None
    pais: Optional[str] = Field(None, max_length=50)
    activo: Optional[bool] = None
    notas: Optional[str] = None


class Cliente(ClienteBase, BaseInDB):
    """Schema de respuesta para Cliente"""
    pass


class ClienteWithLicencias(Cliente):
    """Schema de Cliente con sus licencias"""
    licencias: List["Licencia"] = []