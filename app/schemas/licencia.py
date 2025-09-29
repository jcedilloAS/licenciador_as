from datetime import datetime
from typing import Optional, List, TYPE_CHECKING
from pydantic import Field
from .base import BaseSchema, BaseInDB

if TYPE_CHECKING:
    from .cliente import Cliente
    from .sistema import Sistema
    from .sesion_activa import SesionActiva


class LicenciaBase(BaseSchema):
    """Schema base para Licencia"""
    cliente_id: int
    sistema_id: int
    fecha_inicio: datetime
    fecha_fin: datetime
    max_sesiones_concurrentes: int = Field(default=1, ge=1, le=100)
    activa: bool = True
    clave_licencia: Optional[str] = Field(None, max_length=100)
    notas: Optional[str] = None


class LicenciaCreate(LicenciaBase):
    """Schema para crear una licencia"""
    pass


class LicenciaUpdate(BaseSchema):
    """Schema para actualizar una licencia"""
    cliente_id: Optional[int] = None
    sistema_id: Optional[int] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    max_sesiones_concurrentes: Optional[int] = Field(None, ge=1, le=100)
    activa: Optional[bool] = None
    clave_licencia: Optional[str] = Field(None, max_length=100)
    notas: Optional[str] = None


class Licencia(LicenciaBase, BaseInDB):
    """Schema de respuesta para Licencia"""
    pass


class LicenciaWithRelations(Licencia):
    """Schema de Licencia con relaciones completas"""
    cliente: Optional["Cliente"] = None
    sistema: Optional["Sistema"] = None
    sesiones_activas: List["SesionActiva"] = []


class LicenciaStatus(BaseSchema):
    """Schema para el estado de una licencia"""
    id: int
    activa: bool
    fecha_fin: datetime
    sesiones_activas: int
    max_sesiones_concurrentes: int
    puede_crear_sesion: bool