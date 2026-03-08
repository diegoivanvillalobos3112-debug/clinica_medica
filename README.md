# Clinica Medica - API REST

Sistema de gestion de pacientes, citas medicas y recetas con arquitectura en capas.

## Tecnologias
- Python 3.12
- FastAPI
- MySQL (MySQL Workbench)
- SQLAlchemy
- PyMySQL
- Python-dotenv

## Estructura del Proyecto
```
clinica_medica/
├── main.py
├── requirements.txt
├── .env
├── app/
│   ├── database/
│   │   └── db.py
│   ├── models/
│   │   └── models.py
│   ├── schemas/
│   │   └── schemas.py
│   ├── crud/
│   │   └── crud.py
│   └── routes/
│       └── routes.py
```

## Instalacion

1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/clinica_medica.git
cd clinica_medica
```

2. Crear entorno virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instalar dependencias
```bash
pip install -r requirements.txt
```

4. Crear archivo .env con tus datos de MySQL
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_NAME=clinica_medica
```

5. Crear la base de datos en MySQL
```sql
CREATE DATABASE IF NOT EXISTS clinica_medica;
```

6. Ejecutar
```bash
uvicorn main:app --reload
```

## Documentacion
http://127.0.0.1:8000/docs

## Endpoints

### Pacientes
- GET /pacientes/ - Listar pacientes
- POST /pacientes/ - Crear paciente
- GET /pacientes/{id} - Obtener paciente
- PUT /pacientes/{id} - Actualizar paciente
- DELETE /pacientes/{id} - Eliminar paciente

### Citas Medicas
- GET /citas/ - Listar citas
- POST /citas/ - Crear cita
- GET /citas/{id} - Obtener cita
- PUT /citas/{id} - Actualizar cita
- DELETE /citas/{id} - Eliminar cita

### Recetas Medicas
- GET /recetas/ - Listar recetas
- POST /recetas/ - Crear receta
- GET /recetas/{id} - Obtener receta
- PUT /recetas/{id} - Actualizar receta
- DELETE /recetas/{id} - Eliminar receta
