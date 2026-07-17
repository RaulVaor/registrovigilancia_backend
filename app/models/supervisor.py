from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base


class Supervisor(Base):
    """Cuenta del supervisor
    Es quien administra los centro medicos, unidades, vigilantes
    quien puede revisar/descargar los reportes"""
    __tablename__ = "supervisor"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    username = Column(String, nullable=False, unique=True, index=True)
    password_hash = Column(String, nullable=False)
    activo = Column(Boolean, default=True)