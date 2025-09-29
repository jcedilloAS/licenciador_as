# Licenciador AduanaSoft

Sistema de gestión de licencias para productos AduanaSoft (SIGEE, EFC, etc.)

## Funcionalidades

- ✅ Gestión de usuarios y autenticación
- ✅ Administración de clientes
- ✅ Gestión de sistemas (SIGEE, EFC, etc.)
- ✅ Control de licencias con límites de sesiones concurrentes
- ✅ API de validación para sistemas externos
- ✅ Panel de administración

## Instalación

1. Clonar el repositorio
2. Crear entorno virtual: `python -m venv venv`
3. Activar entorno: `source venv/bin/activate` (Linux/Mac) o `venv\Scripts\activate` (Windows)
4. Instalar dependencias: `pip install -r requirements.txt`
5. Configurar `.env` con la configuración de base de datos
6. Ejecutar migraciones: `alembic upgrade head`
7. Ejecutar servidor: `python app/main.py`

## API Endpoints

- **Documentación**: http://localhost:8000/api/v1/docs
- **Health Check**: http://localhost:8000/health

## Uso desde SIGEE

```python
# Ejemplo de validación de licencia desde SIGEE
import httpx

async def validar_licencia_sigee(email_usuario: str):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/api/v1/licencias/validar",
            json={
                "sistema_codigo": "sigee",
                "cliente_identificador": "cliente@empresa.com",
                "usuario_identificador": email_usuario,
                "dispositivo_identificador": "PC-001"
            }
        )
        return response.json()