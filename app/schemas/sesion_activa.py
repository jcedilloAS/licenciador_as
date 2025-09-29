from datetime import datetime
from typing import Optional, Dict, Any, TYPE_CHECKING
from pydantic import Field, IPvAnyAddress
from .base import BaseSchema, BaseInDB

if TYPE_CHECKING:
    from .licencia import Licencia


class SesionActivaBase(BaseSchema):
    """Schema base para SesionActiva"""
    licencia_id: int
    usuario_identificador: str = Field(..., min_length=1, max_length=100)
    dispositivo_identificador: Optional[str] = Field(None, max_length=100)
    ip_address: Optional[str] = None
    user_agent: Optional[str] = Field(None, max_length=500)
    metadata_adicional: Optional[Dict[str, Any]] = None


class SesionActivaCreate(SesionActivaBase):
    """Schema para crear una sesión activa"""
    pass


class SesionActivaUpdate(BaseSchema):
    """Schema para actualizar una sesión activa"""
    dispositivo_identificador: Optional[str] = Field(None, max_length=100)
    ip_address: Optional[str] = None
    user_agent: Optional[str] = Field(None, max_length=500)
    metadata_adicional: Optional[Dict[str, Any]] = None
    ultima_actividad: Optional[datetime] = None


class SesionActiva(SesionActivaBase, BaseInDB):
    """Schema de respuesta para SesionActiva"""
    iniciado_en: datetime
    ultima_actividad: datetime


class SesionActivaWithLicencia(SesionActiva):
    """Schema de SesionActiva con información de licencia"""
    licencia: Optional["Licencia"] = None


class SesionActivaHeartbeat(BaseSchema):
    """Schema para el heartbeat de una sesión"""
    sesion_id: int
    ultima_actividad: Optional[datetime] = None
    metadata_adicional: Optional[Dict[str, Any]] = None


class SesionActivaStats(BaseSchema):
    """Schema para estadísticas de sesiones activas"""
    total_sesiones_activas: int
    por_licencia: Dict[int, int]  # licencia_id -> count
    por_sistema: Dict[int, int]   # sistema_id -> count