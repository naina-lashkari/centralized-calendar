# app/main.py

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.crud import get_user, get_events, create_event
from app.auth import create_token, verify_token

app = FastAPI()

# CORS (Frontend ke liye mandatory)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/login")
def login(data: dict):
    user = get_user(data["username"])

    if not user:
        raise HTTPException(status_code=401, detail="Invalid username")

    # TEMP: Plain password check (tumhara DB plain text hai)
    if data["password"] != user["passwordHash"]:
        raise HTTPException(status_code=401, detail="Invalid password")

    token = create_token(user)

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "userId": user["userId"],
            "username": user["username"],
            "role": user["role"]
        }
    }


@app.get("/events")
def read_events(user=verify_token):
    return get_events()


@app.post("/events")
def add_event(data: dict, user=verify_token):
    create_event(data, user["userId"])
    return {"message": "Event created successfully"}
