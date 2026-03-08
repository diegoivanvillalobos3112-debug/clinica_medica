from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional

class PacienteBase(BaseModel):
    nombre: str
    apellido: str
    fecha_nacimiento: Optional[date] = None
    telefono: Optional[str] = None
    email: Optional[str] = None

class PacienteCreate(PacienteBase):
    pass

class PacienteOut(PacienteBase):
    id: int
    class Config:
        from_attributes = True

class CitaBase(BaseModel):
    paciente_id: int
    doctor: str
    fecha_consulta: datetime
    proxima_cita: Optional[datetime] = None

class CitaCreate(CitaBase):
    pass

class CitaOut(CitaBase):
    id: int
    class Config:
        from_attributes = True

class RecetaBase(BaseModel):
    cita_id: int
    medicamento: str
    dosis: str
    duracion: str

class RecetaCreate(RecetaBase):
    pass

class RecetaOut(RecetaBase):
    id: int
    class Config:
        from_attributes = True
