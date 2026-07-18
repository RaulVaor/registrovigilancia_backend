import secrets

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, security

router = APIRouter(prefix="/auth", tags=["auth"])


"Login de la UNIDAD (dispositivo compartido)"
@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    unidad = db.query(models.Unidad).filter_by(username=form.username, activo=True).first()
    if not unidad or not security.verificar_password(form.password, unidad.password_hash):
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrecta")

    token = security.crear_token_unidad(unidad.id)
    return {
        "access_token": token,
        "token_type": "bearer",
        "unidad_id": unidad.id,
        "nombre_usuario": unidad.nombre,
    }


"Login del Supervisor - cuenta separada de las unidades"
@router.post("/login-supervisor")
def login_supervisor(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    supervisor = db.query(models.Supervisor).filter_by(username=form.username, activo=True).first()
    if not supervisor or not security.verificar_password(form.password, supervisor.password_hash):
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrecta")

    token = security.crear_token_unidad(supervisor.id)
    return {
        "access_token": token,
        "token_type": "bearer",
        "supervisor_id": supervisor.id,
        "nombre_supervisor": supervisor.nombre,
    }