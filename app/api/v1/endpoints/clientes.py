from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.database import get_db
from app.schemas.cliente import Cliente, ClienteCreate, ClienteUpdate, ClienteWithLicencias

router = APIRouter()


@router.get("/", response_model=List[Cliente])
async def get_clientes(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    activo: Optional[bool] = Query(None, description="Filtrar por estado activo"),
    pais: Optional[str] = Query(None, description="Filtrar por país"),
    search: Optional[str] = Query(None, description="Buscar en nombre o NIT"),
    db: Session = Depends(get_db)
):
    """
    Obtener lista de clientes con filtros opcionales
    """
    # TODO: Implementar consulta de clientes
    # - Aplicar filtros de paginación
    # - Filtrar por estado activo
    # - Filtrar por país
    # - Búsqueda por nombre o NIT
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.post("/", response_model=Cliente, status_code=status.HTTP_201_CREATED)
async def create_cliente(
    cliente: ClienteCreate,
    db: Session = Depends(get_db)
):
    """
    Crear un nuevo cliente
    """
    # TODO: Implementar creación de cliente
    # - Validar que el NIT sea único (si se proporciona)
    # - Crear registro en base de datos
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.get("/{cliente_id}", response_model=ClienteWithLicencias)
async def get_cliente(
    cliente_id: int,
    include_licencias: bool = Query(False, description="Incluir licencias del cliente"),
    db: Session = Depends(get_db)
):
    """
    Obtener un cliente específico por ID
    """
    # TODO: Implementar consulta de cliente específico
    # - Buscar cliente por ID
    # - Incluir licencias si se solicita
    # - Retornar 404 si no existe
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.put("/{cliente_id}", response_model=Cliente)
async def update_cliente(
    cliente_id: int,
    cliente_update: ClienteUpdate,
    db: Session = Depends(get_db)
):
    """
    Actualizar información de un cliente
    """
    # TODO: Implementar actualización de cliente
    # - Verificar que el cliente exista
    # - Actualizar solo los campos proporcionados
    # - Validar NIT único si se cambia
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.delete("/{cliente_id}")
async def delete_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """
    Eliminar un cliente (soft delete - marcar como inactivo)
    """
    # TODO: Implementar eliminación de cliente
    # - Verificar que el cliente exista
    # - Verificar que no tenga licencias activas
    # - Marcar como inactivo
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.get("/{cliente_id}/licencias", response_model=List[dict])
async def get_licencias_cliente(
    cliente_id: int,
    activas_solo: bool = Query(False, description="Solo licencias activas"),
    db: Session = Depends(get_db)
):
    """
    Obtener todas las licencias de un cliente específico
    """
    # TODO: Implementar consulta de licencias por cliente
    # - Verificar que el cliente exista
    # - Obtener licencias del cliente
    # - Filtrar por activas si se solicita
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )