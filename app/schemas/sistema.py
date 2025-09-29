from typing import Optional, List, TYPE_CHECKING
from pydantic import Field, HttpUrl
from .base import BaseSchema, BaseInDB

if TYPE_CHECKING:
    from .licencia import Licencia


class SistemaBase(BaseSchema):
    """Schema base para Sistema"""
    nombre: str = Field(..., min_length=1, max_length=100)
    codigo: str = Field(..., min_length=1, max_length=50, pattern="^[a-z0-9_]+$")
    descripcion: Optional[str] = None
    version: Optional[str] = Field(None, max_length=20)
    activo: bool = True
    url_validacion: Optional[HttpUrl] = None


class SistemaCreate(SistemaBase):
    """Schema para crear un sistema"""
    pass


class SistemaUpdate(BaseSchema):
    """Schema para actualizar un sistema"""
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    codigo: Optional[str] = Field(None, min_length=1, max_length=50, pattern="^[a-z0-9_]+$")
    descripcion: Optional[str] = None
    version: Optional[str] = Field(None, max_length=20)
    activo: Optional[bool] = None
    url_validacion: Optional[HttpUrl] = None


class Sistema(SistemaBase, BaseInDB):
    """Schema de respuesta para Sistema"""
    pass


class SistemaWithLicencias(Sistema):
    """Schema de Sistema con sus licencias"""
    # Forward reference to avoid circular imports
    licencias: List["Licencia"] = []