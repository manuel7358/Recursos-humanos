# Sistema de Gestión de Recursos Humanos (FastAPI + PostgreSQL)

Este es un sistema moderno y estético para la gestión de recursos humanos, construido con FastAPI para el backend y PostgreSQL como base de datos.

## Características
- **Autenticación Segura**: Login con JWT y cookies seguras.
- **Dashboard Estético**: Interfaz limpia con estadísticas clave y gestión de empleados.
- **Gestión de Empleados**: CRUD completo (Crear, Ver, Eliminar) para el personal.
- **Base de Datos Robusta**: Integración con PostgreSQL utilizando SQLAlchemy.

## Requisitos Previos
- Python 3.8+
- PostgreSQL instalado y en ejecución.

## Instalación y Configuración

1. **Clonar el repositorio** (ya realizado).

2. **Crear y activar un entorno virtual**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Linux/macOS
   # o
   venv\Scripts\activate     # En Windows
   ```

3. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar la Base de Datos**:
   Asegúrate de que tu base de datos PostgreSQL esté creada. El sistema intentará conectarse usando las siguientes credenciales (puedes cambiarlas en el archivo `.env`):
   - **DB Name**: Recurso_humanos
   - **User**: admin
   - **Password**: LM20063
   - **Host**: localhost
   - **Port**: 5432

5. **Iniciar la Aplicación**:
   Ejecuta el servidor con uvicorn:
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Acceder al Sistema**:
   Abre tu navegador en: [http://localhost:8000](http://localhost:8000)

## Credenciales de Administrador
El sistema crea automáticamente un usuario administrador en el primer arranque:
- **Usuario**: admin
- **Contraseña**: lm20063@

## Estructura del Proyecto
- `app/main.py`: Punto de entrada y configuración de FastAPI.
- `app/models.py`: Definición de las tablas de la base de datos.
- `app/routers/`: Lógica de las rutas (Auth, Empleados, Dashboard).
- `app/templates/`: Plantillas HTML con Jinja2.
- `app/static/`: Archivos CSS para el diseño estético.

---
Desarrollado con ❤️ por Gemini CLI.
