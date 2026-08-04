from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import auth, supervisor


#Crea las tablas en PostgreSQL si todavía no existen
#(lo mismo que Base.metadata.create_all() en seed.py)
#pero aquí corre automáticamente cada vez que arranca el servidor
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sitema de registro de vigilantes - Version 1.0")

#En producción, reemplazar "*" por el dominio real de la app/servidor
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#Con estas lineas, se conecta las rutas definidas en auth.py y supervisor.py,
# de la carpeta routers, con la aplicacion principal
app.include_router(auth.router)
app.include_router(supervisor.router)


@app.get("/")
def  root():
    return {"status": "ok", "servicio": "Sistema de registro de vigilantes - Version 1.0"}