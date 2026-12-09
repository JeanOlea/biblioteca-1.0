# Sistema de Biblioteca 1.0

## Descripción
Sistema básico de gestión bibliotecaria, hecho con fines puramente de práctica y estudio.

## Funcionalidades

### Gestión de autores
- Registrar, consultar, modificar y eliminar autores.

### Gestión de libros
- Registrar, consultar, modificar y eliminar libros.

### Gestión de préstamos
- Administrar los préstamos de libros.

### Validaciones
- Validación de datos ingresados por el usuario.

### Registro de eventos
- Registro de eventos y actividad mediante logs.

## Tecnologías

- Python 3.10 o superior (se utiliza `match/case`).
- MySQL.
- `mysql-connector-python`.
- `python-dotenv`.
- `prompt-toolkit`

## Instalación y ejecució
Sigue los siguientes pasos para descargar e instalar las dependencias necesarias para ejecutar el proyecto.

Crea y activa un entorno virtual:

UBICACIÓN_DEL_PROYECTO> python -m venv .venv

UBICACIÓN_DEL_PROYECTO> .\.venv\Scripts\Activate.ps1    

Instala las dependencias:

UBICACIÓN_DEL_PROYECTO> python -m pip install -r requirements.txt   

Ejecuta el proyecto:

UBICACIÓN_DEL_PROYECTO> python.exe main.py      