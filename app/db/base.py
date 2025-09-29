# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base  # noqa
from app.models.usuario import Usuario  # noqa
from app.models.cliente import Cliente  # noqa
from app.models.sistema import Sistema  # noqa
from app.models.licencia import Licencia  # noqa
from app.models.sesion_activa import SesionActiva  # noqa