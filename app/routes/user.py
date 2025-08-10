from fastapi import APIRouter, HTTPException
from app.auth.jwt_handler import sign_jwt
from app.schemas.user import UserSignup, UserLogin

router = APIRouter()
fake_users_db = {}

@router.post("/signup")
def signup(user: UserSignup):
    if user.email in fake_users_db:
        raise HTTPException(status_code=400, detail="User already exists")
    fake_users_db[user.email] = user.password
    return sign_jwt(user.email)

@router.post("/signin")
def signin(user: UserLogin):
    if fake_users_db.get(user.email) != user.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return sign_jwt(user.email)
