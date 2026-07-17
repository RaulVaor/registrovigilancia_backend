import os
from dotenv import load_dotenv

#Esta linea busca un archivo .env
#Y carga su contienido como variables de entorno del sistema
load_dotenv()

class Settings:
    #Busca una variable de entorno llamada DATABASE_URL
    #Si no la encuentra, devuelve el segundo argumento respaldo
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/unidadvigilancia")
    #Busca la clave que se usa para firmar los tokens JWT
    #(el pase que recibe una unidad para hacer login)
    SECRET_KEY: str = os.getenv("SECRET_KEY", "secret")
    #Es el algoritmo cripográfico que usamos siempre para firmar los tokens
    ALGORITHM: str = "HS256"
    #Define cuántos días dura la sesión
    ACCESS_TOKEN_EXPIRE_DAYS: int = 365

#Crea un objeto real a partir del molde Settings
settings = Settings()