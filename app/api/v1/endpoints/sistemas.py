from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.database import get_db
from app.schemas.sistema import Sistema, SistemaCreate, SistemaUpdate, SistemaWithLicencias

router = APIRouter()


@router.get("/", response_model=List[Sistema])
async def get_sistemas(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    activo: Optional[bool] = Query(None, description="Filtrar por estado activo"),
    search: Optional[str] = Query(None, description="Buscar en nombre o código"),
    db: Session = Depends(get_db)
):
    """
    Obtener lista de sistemas con filtros opcionales
    """
    # TODO: Implementar consulta de sistemas
    # - Aplicar filtros de paginación
    # - Filtrar por estado activo
    # - Búsqueda por nombre o código
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.post("/", response_model=Sistema, status_code=status.HTTP_201_CREATED)
async def create_sistema(
    sistema: SistemaCreate,
    db: Session = Depends(get_db)
):
    """
    Crear un nuevo sistema
    """
    # TODO: Implementar creación de sistema
    # - Validar que el código sea único
    # - Validar que el nombre sea único
    # - Crear registro en base de datos
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.get("/{sistema_id}", response_model=SistemaWithLicencias)
async def get_sistema(
    sistema_id: int,
    include_licencias: bool = Query(False, description="Incluir licencias del sistema"),
    db: Session = Depends(get_db)
):
    """
    Obtener un sistema específico por ID
    """
    # TODO: Implementar consulta de sistema específico
    # - Buscar sistema por ID
    # - Incluir licencias si se solicita
    # - Retornar 404 si no existe
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.get("/codigo/{codigo}", response_model=Sistema)
async def get_sistema_by_codigo(
    codigo: str,
    db: Session = Depends(get_db)
):
    """
    Obtener un sistema por su código único
    """
    # TODO: Implementar consulta de sistema por código
    # - Buscar sistema por código
    # - Retornar 404 si no existe
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.put("/{sistema_id}", response_model=Sistema)
async def update_sistema(
    sistema_id: int,
    sistema_update: SistemaUpdate,
    db: Session = Depends(get_db)
):
    """
    Actualizar información de un sistema
    """
    # TODO: Implementar actualización de sistema
    # - Verificar que el sistema exista
    # - Actualizar solo los campos proporcionados
    # - Validar unicidad de código y nombre si se cambian
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.delete("/{sistema_id}")
async def delete_sistema(
    sistema_id: int,
    db: Session = Depends(get_db)
):
    """
    Eliminar un sistema (soft delete - marcar como inactivo)
    """
    # TODO: Implementar eliminación de sistema
    # - Verificar que el sistema exista
    # - Verificar que no tenga licencias activas
    # - Marcar como inactivo
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.get("/{sistema_id}/licencias", response_model=List[dict])
async def get_licencias_sistema(
    sistema_id: int,
    activas_solo: bool = Query(False, description="Solo licencias activas"),
    db: Session = Depends(get_db)
):
    """
    Obtener todas las licencias de un sistema específico
    """
    # TODO: Implementar consulta de licencias por sistema
    # - Verificar que el sistema exista
    # - Obtener licencias del sistema
    # - Filtrar por activas si se solicita
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )