from sqlalchemy.orm import Session
from app.models.models import Paciente, Cita, Receta
from app.schemas.schemas import PacienteCreate, CitaCreate, RecetaCreate

def get_pacientes(db: Session): return db.query(Paciente).all()
def get_paciente(db: Session, id: int): return db.query(Paciente).filter(Paciente.id == id).first()
def create_paciente(db: Session, d: PacienteCreate):
    obj = Paciente(**d.dict()); db.add(obj); db.commit(); db.refresh(obj); return obj
def update_paciente(db: Session, id: int, d: PacienteCreate):
    obj = get_paciente(db, id)
    if obj:
        [setattr(obj, k, v) for k, v in d.dict().items()]
        db.commit(); db.refresh(obj)
    return obj
def delete_paciente(db: Session, id: int):
    obj = get_paciente(db, id)
    if obj: db.delete(obj); db.commit()
    return obj

def get_citas(db: Session): return db.query(Cita).all()
def get_cita(db: Session, id: int): return db.query(Cita).filter(Cita.id == id).first()
def create_cita(db: Session, d: CitaCreate):
    obj = Cita(**d.dict()); db.add(obj); db.commit(); db.refresh(obj); return obj
def update_cita(db: Session, id: int, d: CitaCreate):
    obj = get_cita(db, id)
    if obj:
        [setattr(obj, k, v) for k, v in d.dict().items()]
        db.commit(); db.refresh(obj)
    return obj
def delete_cita(db: Session, id: int):
    obj = get_cita(db, id)
    if obj: db.delete(obj); db.commit()
    return obj

def get_recetas(db: Session): return db.query(Receta).all()
def get_receta(db: Session, id: int): return db.query(Receta).filter(Receta.id == id).first()
def create_receta(db: Session, d: RecetaCreate):
    obj = Receta(**d.dict()); db.add(obj); db.commit(); db.refresh(obj); return obj
def update_receta(db: Session, id: int, d: RecetaCreate):
    obj = get_receta(db, id)
    if obj:
        [setattr(obj, k, v) for k, v in d.dict().items()]
        db.commit(); db.refresh(obj)
    return obj
def delete_receta(db: Session, id: int):
    obj = get_receta(db, id)
    if obj: db.delete(obj); db.commit()
    return obj
