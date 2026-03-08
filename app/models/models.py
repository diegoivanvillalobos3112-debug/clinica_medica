from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database.db import Base

class Paciente(Base):
    __tablename__ = "pacientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    fecha_nacimiento = Column(Date)
    telefono = Column(String(20))
    email = Column(String(100), unique=True)
    citas = relationship("Cita", back_populates="paciente")

class Cita(Base):
    __tablename__ = "citas"
    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"), nullable=False)
    doctor = Column(String(100), nullable=False)
    fecha_consulta = Column(DateTime, nullable=False)
    proxima_cita = Column(DateTime, nullable=True)
    paciente = relationship("Paciente", back_populates="citas")
    recetas = relationship("Receta", back_populates="cita")

class Receta(Base):
    __tablename__ = "recetas"
    id = Column(Integer, primary_key=True, index=True)
    cita_id = Column(Integer, ForeignKey("citas.id"), nullable=False)
    medicamento = Column(String(150), nullable=False)
    dosis = Column(String(100), nullable=False)
    duracion = Column(String(100), nullable=False)
    cita = relationship("Cita", back_populates="recetas")
