from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from app.database import Base

class CentroMedico(Base):
    """Hospital o Centro Medico donde se prestan servicios de vigilancia"""
    __tablename__ = "centro_medico"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    direccion = Column(String, nullable=False)
    distrito = Column(String, nullable=False)
    provincia = Column(String, nullable=False)
    departamento = Column(String, nullable=False)
    activo = Column(Boolean, default=True)

    #Sirve para poder conectar unidades con un centro medico
    unidades = relationship("Unidad", back_populates="centros_medicos")