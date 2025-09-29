from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """Schema base con configuración común"""
    model_config = ConfigDict(from_attributes=True)


class TimestampMixin(BaseModel):
    """Mixin para campos de auditoría comunes"""
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class BaseInDB(BaseSchema, TimestampMixin):
    """Schema base para objetos que vienen de la base de datos"""
    id: int