from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import sys
import os
import importlib

# adiciona /app (raiz do projeto dentro do container) ao sys.path quando executado dentro do container
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE_DIR)

# tenta localizar metadata do projeto (SQLModel.metadata é prioridade)
target_metadata = None

# 1) tenta SQLModel.metadata (recomendado se você usa sqlmodel)
try:
    from sqlmodel import SQLModel
    target_metadata = SQLModel.metadata
except Exception:
    target_metadata = None

# 2) tenta autoprobing em módulos comuns do seu projeto (ajuste se necessário)
candidates = [
    "app.models_transactions",  # aqui está sua model Transaction
    "app.models",
    "app.database",
    "app.db",
]
for mod in candidates:
    if target_metadata is not None:
        break
    try:
        m = importlib.import_module(mod)
        # se o módulo exporta SQLModel, pega metadata
        if hasattr(m, "SQLModel") and hasattr(m.SQLModel, "metadata"):
            target_metadata = m.SQLModel.metadata
            break
        # se o módulo exporta Base (como declarative_base()), tenta Base.metadata
        if hasattr(m, "Base") and hasattr(m.Base, "metadata"):
            target_metadata = m.Base.metadata
            break
    except Exception:
        continue

if target_metadata is None:
    raise ImportError(
        "env.py: não conseguiu localizar target_metadata. Verifique onde seu projeto define Base/SQLModel."
    )

# Alembic config
config = context.config

# logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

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
            compare_type=True,  # útil para detectar mudanças de tipo
        )
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
