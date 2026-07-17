from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from app.database import Base

class Vigilante(Base):
    __tablename__ = "vigilante"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    apellido = Column(String, nullable=False)
    documento = Column(String(8), nullable=False, unique=True, index=True) #DNI
    celular_personal = Column(String, nullable=True)
    correo_personal = Column(String, nullable=True)
    activo = Column(Boolean, default=True)

    unidades = relationship("UnidadVigilante", back_populates="vigilantes")