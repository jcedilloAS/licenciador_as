from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import Annotated

from app.db.database import get_db
from app.schemas.auth import Token, LoginRequest, MessageResponse
from app.schemas.usuario import Usuario, UsuarioCreate

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


@router.post("/register", response_model=Usuario, status_code=status.HTTP_201_CREATED)
async def register_user(
    user_data: UsuarioCreate,
    db: Session = Depends(get_db)
):
    """
    Registrar un nuevo usuario en el sistema
    """
    # TODO: Implementar lógica de registro
    # - Verificar que el email no exista
    # - Hashear la contraseña
    # - Crear usuario en base de datos
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.post("/login", response_model=Token)
async def login_user(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(get_db)
):
    """
    Iniciar sesión con email y contraseña
    """
    # TODO: Implementar lógica de login
    # - Verificar credenciales
    # - Generar JWT token
    # - Retornar token de acceso
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.post("/logout", response_model=MessageResponse)
async def logout_user(
    token: Annotated[str, Depends(oauth2_scheme)]
):
    """
    Cerrar sesión del usuario (invalidar token)
    """
    # TODO: Implementar logout
    # - Agregar token a lista negra
    # - Confirmar logout exitoso
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )


@router.get("/me", response_model=Usuario)
async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Session = Depends(get_db)
):
    """
    Obtener información del usuario actual
    """
    # TODO: Implementar obtener usuario actual
    # - Decodificar JWT token
    # - Obtener usuario de base de datos
    # - Retornar información del usuario
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint en desarrollo"
    )