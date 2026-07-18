from datetime import datetime, timedelta

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app import models

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme_unidad = OAuth2PasswordBearer(tokenUrl="/auth/login")
oauth2_scheme_supervisor = OAuth2PasswordBearer(tokenUrl="/auth/login-supervisor")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verificar_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)

def crear_token_unidad(unidad_id: int) -> str:
    expira = datetime.utcnow() + timedelta(days=settings.ACCESS_TOKEN_EXPIRE_DAYS)
    payload = {"unidad_id": unidad_id, "exp": expira}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def crea_token_supervisor(supervisor_id: int) -> str:
    expira = datetime.utcnow() + timedelta(days=settings.ACCESS_TOKEN_EXPIRE_DAYS)
    payload = {"supervisor_id": supervisor_id, "exp": expira}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def get_unidad_actual(
        token: str = Depends(oauth2_scheme_unidad),
        db: Session = Depends(get_db),
) -> models.Unidad:
    credenciales_invalidas = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciales invalidas o sesión expirada",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        unidad_id = payload.get("unidad_id")
        if unidad_id is None:
            raise credenciales_invalidas
    except JWTError:
        raise credenciales_invalidas

    unidad = db.query(models.Unidad).filter_by(id=unidad_id, activo=True).first()
    if not unidad:
        raise credenciales_invalidas
    return unidad

def get_supervisor_actual(
        token: str = Depends(oauth2_scheme_supervisor),
        db: Session = Depends(get_db),
) -> models.Supervisor:
    credenciales_invalidas = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciales inválidas o sesión expirada",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        supervisor_id = payload.get("supervisor_id")
        if supervisor_id is None:
            raise credenciales_invalidas
    except JWTError:
        raise credenciales_invalidas

    supervisor = db.query(models.Supervisor).filter_by(id=supervisor_id, activo=True).first()
    if not supervisor:
        raise credenciales_invalidas
    return supervisor


