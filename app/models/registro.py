from sqlalchemy import Column, Integer, DateTime, ForeignKey, Nullable
from sqlalchemy.orm import relationship

from app.database import Base


class Registro(Base):
    """El reporte real enviado por la unidad (V1 = reporte con un botón)"""
    __tablename__ = "registro"

    id = Column(Integer, primary_key=True)
    franja_id = Column(Integer, ForeignKey("franja_reporte.id"), unique=True, nullable=False)
    unidad_id = Column(Integer, ForeignKey("unidad.id"), nullable=False)
    timestamp = Column(DateTime, nullable=False)

    franja = relationship("FranjaReporte", back_populates="registros")