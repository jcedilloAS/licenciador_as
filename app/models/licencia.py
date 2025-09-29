from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class Licencia(Base):
    __tablename__ = "licencias"
    
    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    sistema_id = Column(Integer, ForeignKey("sistemas.id"), nullable=False)
    fecha_inicio = Column(DateTime, nullable=False)
    fecha_fin = Column(DateTime, nullable=False)
    max_sesiones_concurrentes = Column(Integer, default=1)
    activa = Column(Boolean, default=True)
    clave_licencia = Column(String, unique=True)  # Clave única de la licencia
    notas = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    cliente = relationship("Cliente", back_populates="licencias")
    sistema = relationship("Sistema", back_populates="licencias")
    sesiones_activas = relationship("SesionActiva", back_populates="licencia")