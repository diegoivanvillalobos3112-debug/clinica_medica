from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.schemas.schemas import PacienteCreate, PacienteOut, CitaCreate, CitaOut, RecetaCreate, RecetaOut
from app.crud import crud
from typing import List

router = APIRouter()

@router.get("/pacientes/", response_model=List[PacienteOut], tags=["Pacientes"])
def listar_pacientes(db: Session = Depends(get_db)): return crud.get_pacientes(db)

@router.post("/pacientes/", response_model=PacienteOut, tags=["Pacientes"])
def crear_paciente(d: PacienteCreate, db: Session = Depends(get_db)): return crud.create_paciente(db, d)

@router.get("/pacientes/{id}", response_model=PacienteOut, tags=["Pacientes"])
def obtener_paciente(id: int, db: Session = Depends(get_db)):
    p = crud.get_paciente(db, id)
    if not p: raise HTTPException(404, "Paciente no encontrado")
    return p

@router.put("/pacientes/{id}", response_model=PacienteOut, tags=["Pacientes"])
def actualizar_paciente(id: int, d: PacienteCreate, db: Session = Depends(get_db)):
    p = crud.update_paciente(db, id, d)
    if not p: raise HTTPException(404, "Paciente no encontrado")
    return p

@router.delete("/pacientes/{id}", tags=["Pacientes"])
def eliminar_paciente(id: int, db: Session = Depends(get_db)):
    if not crud.delete_paciente(db, id): raise HTTPException(404, "Paciente no encontrado")
    return {"mensaje": "Paciente eliminado"}

@router.get("/citas/", response_model=List[CitaOut], tags=["Citas Medicas"])
def listar_citas(db: Session = Depends(get_db)): return crud.get_citas(db)

@router.post("/citas/", response_model=CitaOut, tags=["Citas Medicas"])
def crear_cita(d: CitaCreate, db: Session = Depends(get_db)): return crud.create_cita(db, d)

@router.get("/citas/{id}", response_model=CitaOut, tags=["Citas Medicas"])
def obtener_cita(id: int, db: Session = Depends(get_db)):
    c = crud.get_cita(db, id)
    if not c: raise HTTPException(404, "Cita no encontrada")
    return c

@router.put("/citas/{id}", response_model=CitaOut, tags=["Citas Medicas"])
def actualizar_cita(id: int, d: CitaCreate, db: Session = Depends(get_db)):
    c = crud.update_cita(db, id, d)
    if not c: raise HTTPException(404, "Cita no encontrada")
    return c

@router.delete("/citas/{id}", tags=["Citas Medicas"])
def eliminar_cita(id: int, db: Session = Depends(get_db)):
    if not crud.delete_cita(db, id): raise HTTPException(404, "Cita no encontrada")
    return {"mensaje": "Cita eliminada"}

@router.get("/recetas/", response_model=List[RecetaOut], tags=["Recetas Medicas"])
def listar_recetas(db: Session = Depends(get_db)): return crud.get_recetas(db)

@router.post("/recetas/", response_model=RecetaOut, tags=["Recetas Medicas"])
def crear_receta(d: RecetaCreate, db: Session = Depends(get_db)): return crud.create_receta(db, d)

@router.get("/recetas/{id}", response_model=RecetaOut, tags=["Recetas Medicas"])
def obtener_receta(id: int, db: Session = Depends(get_db)):
    r = crud.get_receta(db, id)
    if not r: raise HTTPException(404, "Receta no encontrada")
    return r

@router.put("/recetas/{id}", response_model=RecetaOut, tags=["Recetas Medicas"])
def actualizar_receta(id: int, d: RecetaCreate, db: Session = Depends(get_db)):
    r = crud.update_receta(db, id, d)
    if not r: raise HTTPException(404, "Receta no encontrada")
    return r

@router.delete("/recetas/{id}", tags=["Recetas Medicas"])
def eliminar_receta(id: int, db: Session = Depends(get_db)):
    if not crud.delete_receta(db, id): raise HTTPException(404, "Receta no encontrada")
    return {"mensaje": "Receta eliminada"}
