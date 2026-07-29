import enum
from sqlalchemy import Column, Integer, DateTime, Date, ForeignKey, Enum, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database import Base

class EstadoReporte(str, enum.Enum):
    pendiente = "PENDIENTE"
    reportado = "REPORTADO"
    no_reportado = "NO REPORTADO"


class FranjaReporte(Base):
    """Fuente de verdad de a qué hora se espera un reporte de cada unidad"""
    __tablename__ = "franja_reporte"

    id = Column(Integer, primary_key=True)
    unidad_id = Column(Integer, ForeignKey("unidad.id"), nullable=False)
    hora_programada = Column(DateTime, nullable=False, index=True)
    fecha_turno = Column(DateTime, nullable=False, index=True)
    estado_reporte = Column(Enum(EstadoReporte), default=EstadoReporte.pendiente, nullable=False)

    unidad = relationship("Unidad", back_populates="franjas")
    registros = relationship("Registro", back_populates="franja", uselist=False)

    __table_args__ = (
        UniqueConstraint("unidad_id","hora_programada", name="uq_unidad_hora"),
    )