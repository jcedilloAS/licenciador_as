from fastapi import APIRouter
from app.api.v1.endpoints import auth, usuarios, clientes, sistemas, licencias, sesiones

api_router = APIRouter()

# Incluir todas las rutas
api_router.include_router(auth.router, prefix="/auth", tags=["autenticacion"])
api_router.include_router(usuarios.router, prefix="/usuarios", tags=["usuarios"])
api_router.include_router(clientes.router, prefix="/clientes", tags=["clientes"])
api_router.include_router(sistemas.router, prefix="/sistemas", tags=["sistemas"])
api_router.include_router(licencias.router, prefix="/licencias", tags=["licencias"])
api_router.include_router(sesiones.router, prefix="/sesiones", tags=["sesiones-activas"])