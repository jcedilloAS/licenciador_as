"""Crear tablas iniciales del sistema de licencias

Revision ID: 2b83c8e81803
Revises: 
Create Date: 2025-09-28 21:48:59.493888

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2b83c8e81803'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create usuarios table
    op.create_table('usuarios',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('nombre', sa.String(), nullable=False),
        sa.Column('apellido', sa.String(), nullable=True),
        sa.Column('password_hash', sa.String(), nullable=False),
        sa.Column('activo', sa.Boolean(), nullable=True),
        sa.Column('rol', sa.String(), nullable=True),
        sa.Column('telefono', sa.String(), nullable=True),
        sa.Column('empresa', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_usuarios_email'), 'usuarios', ['email'], unique=True)
    op.create_index(op.f('ix_usuarios_id'), 'usuarios', ['id'], unique=False)

    # Create clientes table
    op.create_table('clientes',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('nombre', sa.String(), nullable=False),
        sa.Column('nit', sa.String(), nullable=True),
        sa.Column('contacto_email', sa.String(), nullable=True),
        sa.Column('contacto_telefono', sa.String(), nullable=True),
        sa.Column('contacto_persona', sa.String(), nullable=True),
        sa.Column('direccion', sa.Text(), nullable=True),
        sa.Column('pais', sa.String(), nullable=True),
        sa.Column('activo', sa.Boolean(), nullable=True),
        sa.Column('notas', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_clientes_id'), 'clientes', ['id'], unique=False)
    op.create_index(op.f('ix_clientes_nombre'), 'clientes', ['nombre'], unique=False)
    op.create_index(op.f('ix_clientes_nit'), 'clientes', ['nit'], unique=True)

    # Create sistemas table
    op.create_table('sistemas',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('nombre', sa.String(), nullable=False),
        sa.Column('codigo', sa.String(), nullable=False),
        sa.Column('descripcion', sa.Text(), nullable=True),
        sa.Column('version', sa.String(), nullable=True),
        sa.Column('activo', sa.Boolean(), nullable=True),
        sa.Column('url_validacion', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_sistemas_codigo'), 'sistemas', ['codigo'], unique=True)
    op.create_index(op.f('ix_sistemas_id'), 'sistemas', ['id'], unique=False)
    op.create_index(op.f('ix_sistemas_nombre'), 'sistemas', ['nombre'], unique=True)

    # Create licencias table
    op.create_table('licencias',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('cliente_id', sa.Integer(), nullable=False),
        sa.Column('sistema_id', sa.Integer(), nullable=False),
        sa.Column('fecha_inicio', sa.DateTime(), nullable=False),
        sa.Column('fecha_fin', sa.DateTime(), nullable=False),
        sa.Column('max_sesiones_concurrentes', sa.Integer(), nullable=True),
        sa.Column('activa', sa.Boolean(), nullable=True),
        sa.Column('clave_licencia', sa.String(), nullable=True),
        sa.Column('notas', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.ForeignKeyConstraint(['cliente_id'], ['clientes.id'], ),
        sa.ForeignKeyConstraint(['sistema_id'], ['sistemas.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_licencias_clave_licencia'), 'licencias', ['clave_licencia'], unique=True)
    op.create_index(op.f('ix_licencias_id'), 'licencias', ['id'], unique=False)

    # Create sesiones_activas table
    op.create_table('sesiones_activas',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('licencia_id', sa.Integer(), nullable=False),
        sa.Column('usuario_identificador', sa.String(), nullable=False),
        sa.Column('dispositivo_identificador', sa.String(), nullable=True),
        sa.Column('ip_address', sa.String(), nullable=True),
        sa.Column('user_agent', sa.String(), nullable=True),
        sa.Column('metadata_adicional', sa.JSON(), nullable=True),
        sa.Column('iniciado_en', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('ultima_actividad', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.ForeignKeyConstraint(['licencia_id'], ['licencias.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_sesiones_activas_id'), 'sesiones_activas', ['id'], unique=False)


def downgrade() -> None:
    # Drop tables in reverse order
    op.drop_index(op.f('ix_sesiones_activas_id'), table_name='sesiones_activas')
    op.drop_table('sesiones_activas')
    op.drop_index(op.f('ix_licencias_id'), table_name='licencias')
    op.drop_index(op.f('ix_licencias_clave_licencia'), table_name='licencias')
    op.drop_table('licencias')
    op.drop_index(op.f('ix_sistemas_nombre'), table_name='sistemas')
    op.drop_index(op.f('ix_sistemas_id'), table_name='sistemas')
    op.drop_index(op.f('ix_sistemas_codigo'), table_name='sistemas')
    op.drop_table('sistemas')
    op.drop_index(op.f('ix_clientes_nit'), table_name='clientes')
    op.drop_index(op.f('ix_clientes_nombre'), table_name='clientes')
    op.drop_index(op.f('ix_clientes_id'), table_name='clientes')
    op.drop_table('clientes')
    op.drop_index(op.f('ix_usuarios_id'), table_name='usuarios')
    op.drop_index(op.f('ix_usuarios_email'), table_name='usuarios')
    op.drop_table('usuarios')
