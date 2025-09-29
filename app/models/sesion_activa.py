from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class SesionActiva(Base):
    __tablename__ = "sesiones_activas"
    
    id = Column(Integer, primary_key=True, index=True)
    licencia_id = Column(Integer, ForeignKey("licencias.id"), nullable=False)
    usuario_identificador = Column(String, nullable=False)  # email, username, etc
    dispositivo_identificador = Column(String)
    ip_address = Column(String)
    user_agent = Column(String)
    metadata_adicional = Column(JSON)  # Info adicional del sistema
    iniciado_en = Column(DateTime(timezone=True), server_default=func.now())
    ultima_actividad = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    licencia = relationship("Licencia", back_populates="sesiones_activas")