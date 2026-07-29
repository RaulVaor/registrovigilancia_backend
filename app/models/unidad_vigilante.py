from datetime import datetime

from sqlalchemy import Column, Integer, ForeignKey, Boolean, DateTime, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database import Base

class UnidadVigilante(Base):
    """Relación simple vigilante <-> unidad para V1"""
    __tablename__ = "unidad_vigilante"

    id = Column(Integer, primary_key=True)
    unidad_id = Column(Integer, ForeignKey("unidad.id"), nullable=False)
    vigilante_id = Column(Integer, ForeignKey("vigilante.id"), nullable=False)
    activo = Column(Boolean, default=True)
    creado_en = Column(DateTime, default=datetime.utcnow)

    unidad = relationship("Unidad", back_populates="vigilantes")
    vigilantes = relationship("Vigilante", back_populates="unidades")

    __table_args__ = (
        UniqueConstraint("unidad_id", "vigilante_id", name="uq_unidad_vigilante"),
    )