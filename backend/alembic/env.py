from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool, create_engine
from alembic import context
import os
import sys

# ===============================
# PATH DO PROJETO
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE_DIR)

# ===============================
# IMPORTS DOS MODELS (CRÍTICO)
# ===============================
from sqlmodel import SQLModel
from app.models import User, Transaction

target_metadata = SQLModel.metadata

# ===============================
# CONFIG ALEMBIC
# ===============================
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ===============================
# DATABASE URL (ENV)
# ===============================
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL não definida no ambiente")

# ===============================
# MIGRATIONS OFFLINE
# ===============================
def run_migrations_offline():
    context.configure(
        url=DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()

# ===============================
# MIGRATIONS ONLINE
# ===============================
def run_migrations_online():
    connectable = create_engine(
        DATABASE_URL,
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()

# ===============================
# ENTRYPOINT
# ===============================
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
