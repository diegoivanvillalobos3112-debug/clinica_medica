from fastapi import FastAPI
from app.database.db import Base, engine
from app.routes.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Clinica Medica",
    description="Sistema de gestion de pacientes, citas medicas y recetas - Arquitectura en Capas (CRUD)",
    version="1.0.0"
)

app.include_router(router)

@app.get("/", tags=["Inicio"])
def root():
    return {"mensaje": "Bienvenido al sistema de Clinica Medica"}
