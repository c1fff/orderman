from authx import AuthX, AuthXConfig
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from src.config import settings

security_scheme = HTTPBearer()

config = AuthXConfig()
config.JWT_SECRET_KEY = settings.SECRET_KEY
config.JWT_ACCESS_COOKIE_NAME = "my_access_token"
config.JWT_TOKEN_LOCATION = ["cookies"]
ALGORITHM = settings.ALGORITHM
security = AuthX(config=config)

def decode_token(token: str):
    try:
        payload = jwt.decode(token, config.JWT_SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security_scheme)):
    token = credentials.credentials
    return decode_token(token)

def require_admin(user = Depends(get_current_user)):
    if user["kellner_role"] != "admin":
        raise HTTPException(403, "Admins only")
    return user

def require_oberkellner(user = Depends(get_current_user)):
    if user["kellner_role"] == "kellner":
        raise HTTPException(403, "Not enough rights")
    return user





