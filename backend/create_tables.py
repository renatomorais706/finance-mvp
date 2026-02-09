"""
create_tables.py
Cria tabelas do projeto usando SQLModel.metadata.
Descobre o engine automaticamente em vários módulos possíveis.
"""

import importlib
import sys
import os
from sqlmodel import SQLModel

# Garantir que o projeto (pasta /app) esteja no sys.path
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # backend/.. → raíz do projeto
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

engine = None

# Módulos onde o engine pode estar (tentamos todos)
candidates_engine = [
    "app.db",          # comum
    "app.database",    # comum
    "app.core.db",     # variação
    "db",              # fallback
]

for modname in candidates_engine:
    try:
        m = importlib.import_module(modname)
        if hasattr(m, "engine"):
            engine = getattr(m, "engine")
            print(f"[OK] Usando engine de {modname}")
            break
    except Exception:
        continue

# Importar models para garantir que SQLModel.metadata tenha todas as tabelas
try:
    import app.models_transactions as models_transactions
    print("[OK] Models importadas de app.models_transactions")
except Exception:
    try:
        import app.models as models
        print("[OK] Models importadas de app.models")
    except Exception:
        print("[WARN] Nenhum módulo de models pôde ser importado automaticamente.")

if engine is None:
    raise RuntimeError(
        "ERRO: Não consegui localizar 'engine'. Verifique se app/db.py ou app/database.py existem e exportam engine."
    )

def main():
    SQLModel.metadata.create_all(engine)
    print("[OK] Tabelas criadas (se não existiam).")

if __name__ == "__main__":
    main()
