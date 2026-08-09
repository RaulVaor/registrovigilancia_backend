"""
Los schemas describen la forma de los datos que entran y salen de tu API
"""

from typing import Optional
from pydantic import BaseModel, field_validator, EmailStr


#-----------------Centro Medico---------------
"""
Form determina que datos acepta tu API cuando alguien crea
o envía algo.
"""
class CentroMedicoForm(BaseModel):
    nombre:str
    direccion: Optional[str] = None
    distrito: Optional[str] = None
    provincia: Optional[str] = None
    departamento: Optional[str] = None
"""
Con Output determina que datos devuelve tu API cuando alguien consulta algo
"""
class CentroMedicoOut(CentroMedicoForm):
    id: int
    #class config le dice a Pydantic "vas a recibir un objeto de SQLAlchemy
    # así que debes leer sus atributos con .nombre .id, en vez de esperar objeto["nombre"]
    class Config:
        from_attributes = True


#--------------Unidad---------------------------
class UnidadForm(BaseModel):
    nombre:str
    centro_medico_id: int
    username: str
    password: str
"""
La razón por la que el output del CentroMedico hereda los datos del form,
y no sucede lo mismo con el output de Unidad, es para evitar que arrastre el campo password,
lo que provocaría la posibilidad de que se filtre la contraseña
"""
class UnidadOut(BaseModel):
    id: int
    nombre: str
    centro_medico_id: int
    username: str

    class Config:
        from_attributes = True


#--------------------Vigilante----------------
class VigilanteForm(BaseModel):
    nombre: str
    apellido: str
    documento: str
    celular: Optional[str] = None
    #Valida que el texto tengo formato de correo electrónico
    correo: Optional[EmailStr] = None
    unidad_id: int
    #Este metodo permite validar que el numero de digitos
    #del dni ingresado sean 8
    #field_validator siempre va junto a classmethod
    @field_validator('documento')
    @classmethod
    def validate_dni(cls, v: str) -> str:
        #v.isdigit verifica que el texto solo contenga números
        if not v.isdigit() or len(v) != 8:
            raise ValueError("El DNI debe tener exactamente 8 dígitos")
        return v

class VigilanteOut(BaseModel):
    id: int
    nombre: str
    apellido: str
    documento: str
    celular: Optional[str] = None
    correo: Optional[str] = None

    class Config:
        from_attributes = True