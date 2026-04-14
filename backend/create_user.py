from app.database import SessionLocal
from app.models import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

db = SessionLocal()

user = User(
    email="admin@finance.com",
    hashed_password=get_password_hash("123456"),
    is_active=True,
)

db.add(user)
db.commit()
db.refresh(user)

print("Usuário criado com sucesso:", user.email)
