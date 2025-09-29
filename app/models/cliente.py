from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class Cliente(Base):
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False, index=True)
    nit = Column(String, unique=True)
    contacto_email = Column(String)
    contacto_telefono = Column(String)
    contacto_persona = Column(String)
    direccion = Column(Text)
    pais = Column(String, default="Guatemala")
    activo = Column(Boolean, default=True)
    notas = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    licencias = relationship("Licencia", back_populates="cliente")