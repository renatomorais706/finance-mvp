from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

import os
import sys

# ===============================
# PATH DO PROJETO
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE_DIR)

# ===============================
# IMPORT DOS MODELS (CRÍTICO)
# ===============================
from sqlmodel import SQLModel
from app.models.user import User
from app.models.transaction import Transaction

target_metadata = SQLModel.metadata

# ===============================
# CONFIG ALEMBIC
# ===============================
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ===============================
# MIGRATIONS OFFLINE
# ===============================
def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()

# ===============================
# MIGRATIONS ONLINE
# ===============================
def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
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
