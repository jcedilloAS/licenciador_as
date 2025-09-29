from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.database import get_db
from app.schemas.usuario import Usuario, UsuarioCreate, UsuarioUpdate

router = APIRouter()


@router.get("/", response_model=List[Usuario])
async def get_usuarios(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    activo: Optional[bool] = Query(None, description="Filtrar por estado activo"),
    rol: Optional[str] = Query(None, description="Filtrar por rol"),
    db: Session = Depends(get_db)
):
    """
    Obtener lista de usuarios con filtros opcionales
    """
    # TODO: Implementar consulta de usuarios
    # - Aplicar filtros de paginación
    # - Filtrar por estado activo si se proporciona
    # - Filtrar por rol si se proporciona
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.post("/", response_model=Usuario, status_code=status.HTTP_201_CREATED)
async def create_usuario(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db)
):
    """
    Crear un nuevo usuario
    """
    # TODO: Implementar creación de usuario
    # - Validar que el email no exista
    # - Hashear la contraseña
    # - Crear registro en base de datos
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.get("/{usuario_id}", response_model=Usuario)
async def get_usuario(
    usuario_id: int,
    db: Session = Depends(get_db)
):
    """
    Obtener un usuario específico por ID
    """
    # TODO: Implementar consulta de usuario específico
    # - Buscar usuario por ID
    # - Retornar 404 si no existe
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.put("/{usuario_id}", response_model=Usuario)
async def update_usuario(
    usuario_id: int,
    usuario_update: UsuarioUpdate,
    db: Session = Depends(get_db)
):
    """
    Actualizar información de un usuario
    """
    # TODO: Implementar actualización de usuario
    # - Verificar que el usuario exista
    # - Actualizar solo los campos proporcionados
    # - Validar email único si se cambia
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.delete("/{usuario_id}")
async def delete_usuario(
    usuario_id: int,
    db: Session = Depends(get_db)
):
    """
    Eliminar un usuario (soft delete - marcar como inactivo)
    """
    # TODO: Implementar eliminación de usuario
    # - Verificar que el usuario exista
    # - Marcar como inactivo en lugar de eliminar físicamente
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )