"""
ARCHIVO PARA PROBAR LOS DATOS
Script de datos de prueba

Crea:
- 1 centro medico
- 1 unidad (usuario: unidad1 / contraseña: a113
- 4 vigilantes asignados a esa unidad
- 1 supervisor (usuario: admin / contraseña: admin101

No se preocupen por correrlo varias veces,
cada bloque revisa primero si el dato ya existe antes de crearlo,
no se van a crear duplicados
"""
from app.database import SessionLocal, engine, Base
from app import security, models
from app.models import CentroMedico, Unidad, Vigilante, UnidadVigilante, Supervisor
from app.security import hash_password

#Crea las tablas en PostgreSQL si todavía no existen
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# ---------------Centro Medico------------
centro = db.query(CentroMedico).filter_by(nombre="Hospital General").first()
if not centro:
    centro = CentroMedico(
        nombre="Hospital General",
        direccion="Av. Falsa 123",
        distrito="Cercado de Lima",
        provincia="Lima",
        departamento="Lima",
    )
    db.add(centro)
    db.commit()
    db.refresh(centro)
    print(f"Centro médico creado: {centro.nombre} (id={centro.id})")
#-----------------------------------------------------



#---------------------Unidad--------------------
unidad = db.query(Unidad).filter_by(nombre="unidad1").first
if not unidad:
    unidad = Unidad(
        nombre="Unidad1 - Puerta Emergencia",
        centro_medico_id = centro.id,
        username = "unidad1",
        password_hash = hash_password("a113"),
    )
    db.add(unidad)
    db.commit()
    db.refresh(unidad)
    print(f"Unidad creada: {unidad.nombre} (ususario: {unidad.username} / contraseña: {hash_password()})")
#-----------------------------------------------



#----------------Vigilantes-------------------
vigilantes_prueba = [
    #Nombre, apelllido, dni
    ("Jorge", "Vasquez", "45612378"),
    ("Maria", "Benites", "61023154"),
    ("Jose", "Toledo", "51023647"),
    ("Carla", "Truman", "25413685"),
]

for nombre, apellido, dni in vigilantes_prueba:
    existe = db.query(Vigilante).filter_by(documento=dni).first()
    if not existe:
        vigilante = Vigilante(nombre=nombre, apellido=apellido, documento=dni)
        db.add(vigilante)
        db.flush() #Para obtener vigilante.id antes de crear la asignación
        db.add(UnidadVigilante(unidad_id=unidad.id, vigilante_id=vigilante.id))
        db.commit()
        print(f"Vigilante creado {nombre} {apellido} (DNI: {dni})")
#----------------------------------------------------------



#-----------------------------Supervisor-----------------------------
#Este si o si debe ejecutarse en seed
#Porque no hay forma de crear un Supervisor usando Postman
#por temas de seguridad, para que no haya una url de crear supervisor
supervisor = db.query(Supervisor).filter_by(username="admin").first()
if not supervisor:
    supervisor = Supervisor(
        nombre="Administrador",
        username="admin",
        password_hash=hash_password("ad123min"),
    )
    db.add(supervisor)
    db.commit()
    print("Supervisor creado (usuario: admin / contraseña: ad123min)")

db.close()
print("\nListo")
#---------------------------------------------------------------
