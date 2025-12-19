from fastapi import APIRouter, HTTPException
from app.models import LoginRequest, RegisterRequest
from app.crud import get_user, create_user
from app.auth_utils import create_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(data: RegisterRequest):
    if get_user(data.username):
        raise HTTPException(status_code=400, detail="User already exists")

    user = {
        "username": data.username,
        "password": data.password,
        "role": data.role
    }
    create_user(user)
    return {"msg": "User registered successfully"}

@router.post("/login")
def login(data: LoginRequest):
    user = get_user(data.username)

    if not user or user["password"] != data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({
        "username": user["username"],
        "role": user["role"]
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }
