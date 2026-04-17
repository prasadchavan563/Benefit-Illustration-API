from jose import jwt
from datetime import datetime, timedelta
from app.core.config import settings

def create_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=1)
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)