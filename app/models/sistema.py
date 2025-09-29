from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class Sistema(Base):
    __tablename__ = "sistemas"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True, nullable=False)  # SIGEE, EFC, etc.
    codigo = Column(String, unique=True, nullable=False)  # sigee, efc, etc.
    descripcion = Column(Text)
    version = Column(String)
    activo = Column(Boolean, default=True)
    url_validacion = Column(String)  # URL del sistema para callbacks
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    licencias = relationship("Licencia", back_populates="sistema")