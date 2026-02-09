# create_tables.py ? tenta importar modelos por v?rios nomes (plural/singular/typo)
# e cria as tabelas via SQLModel.metadata.create_all(engine)

from sqlmodel import SQLModel
from importlib import import_module

# importa engine do pacote app.db
try:
    # quando executado como -m app.create_tables (dentro do container)
    from .db import engine
except Exception:
    # fallback (executando localmente)
    from db import engine

# nomes poss?veis dos m?dulos de models
_models_to_try = [
    "app.models_transactions",
    "app.models_transaction",
    "app.models_trasaction",  # typo antigo
    "models.transactions",
    "models_transaction",
    "models_trasaction",
]

imported = []
for m in _models_to_try:
    try:
        import_module(m)
        imported.append(m)
    except Exception:
        pass

if not imported:
    print("Aviso: nenhum m?dulo de models foi importado (nenhum nome encontrado). Verifique os arquivos em app/")
else:
    print(\"Importados:\", imported)

print("Creating tables...")
SQLModel.metadata.create_all(engine)
print("Done.")




