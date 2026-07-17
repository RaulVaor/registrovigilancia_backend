from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings

#engine es el objeto que sabe cómo conectarse físicamente a PostgreSQL, usando la URL que le dimos
engine = create_engine(settings.DATABASE_URL)
#Es una fabrica de sesiones
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#Esto crea una clase base especial
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()