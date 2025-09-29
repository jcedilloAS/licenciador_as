# Import base schemas
from .base import BaseSchema, BaseInDB, TimestampMixin

# Import all model schemas
from .usuario import (
    Usuario,
    UsuarioCreate,
    UsuarioUpdate,
    UsuarioUpdatePassword,
    UsuarioInDB,
)

from .cliente import (
    Cliente,
    ClienteCreate,
    ClienteUpdate,
    ClienteWithLicencias,
)

from .sistema import (
    Sistema,
    SistemaCreate,
    SistemaUpdate,
    SistemaWithLicencias,
)

from .licencia import (
    Licencia,
    LicenciaCreate,
    LicenciaUpdate,
    LicenciaWithRelations,
    LicenciaStatus,
)

from .sesion_activa import (
    SesionActiva,
    SesionActivaCreate,
    SesionActivaUpdate,
    SesionActivaWithLicencia,
    SesionActivaHeartbeat,
    SesionActivaStats,
)

# Fix forward references
ClienteWithLicencias.model_rebuild()
SistemaWithLicencias.model_rebuild()
LicenciaWithRelations.model_rebuild()
SesionActivaWithLicencia.model_rebuild()

__all__ = [
    # Base
    "BaseSchema",
    "BaseInDB", 
    "TimestampMixin",
    
    # Usuario
    "Usuario",
    "UsuarioCreate",
    "UsuarioUpdate",
    "UsuarioUpdatePassword",
    "UsuarioInDB",
    
    # Cliente
    "Cliente",
    "ClienteCreate",
    "ClienteUpdate",
    "ClienteWithLicencias",
    
    # Sistema
    "Sistema",
    "SistemaCreate",
    "SistemaUpdate",
    "SistemaWithLicencias",
    
    # Licencia
    "Licencia",
    "LicenciaCreate",
    "LicenciaUpdate",
    "LicenciaWithRelations",
    "LicenciaStatus",
    
    # SesionActiva
    "SesionActiva",
    "SesionActivaCreate",
    "SesionActivaUpdate",
    "SesionActivaWithLicencia",
    "SesionActivaHeartbeat",
    "SesionActivaStats",
]