from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship

from app.database import Base

class Unidad(Base):
    """Puesto de vigilancia (dispositivo compartido por varios vigilantes)
    Se autentica como unidad, no como persona individual"""
    __tablename__ = "unidad"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    centro_medico_id = Column(Integer, ForeignKey("centro_medico.id"), nullable=False)
    username = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    activo = Column(Boolean, default=True)

    # Sirve para poder conectar centro_medico, unidad_vigilante y franja_reporte con unidad
    centros_medicos = relationship("CentroMedico", back_populates="unidades")
    vigilantes = relationship("UnidadVigilante", back_populates="unidad")
    franjas = relationship("FranjaReporte", back_populates="unidad")