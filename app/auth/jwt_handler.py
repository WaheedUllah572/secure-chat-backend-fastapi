from datetime import datetime, timedelta
from jose import jwt
import os

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"

def sign_jwt(user_id: str) -> dict:
    payload = {
        "user_id": user_id,
        "expires": str(datetime.utcnow() + timedelta(hours=2))
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_jwt(token: str) -> dict:
    try:
        decoded_token = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decoded_token if decoded_token["expires"] >= str(datetime.utcnow()) else {}
    except:
        return {}
