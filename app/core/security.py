from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from dotenv import load_dotenv
import os

load_dotenv()

# Correção: O comando correto é os.getenv
SECRET_KEY = os.getenv("SECRET_KEY", "uma_chave_muito_segura_e_longa_aqui")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

# Configuração do contexto de senha
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    """Verifica se a senha pura bate com o hash do banco"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    """Gera o hash da senha, garantindo que não ultrapasse o limite do bcrypt"""
    # O truncate[:72] previne o ValueError que você recebeu
    return pwd_context.hash(password[:72])

def create_access_token(data: dict):
    """Gera o token JWT incluindo o tempo de expiração e o cargo (role)"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)