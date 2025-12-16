from fastapi import FastAPI, Depends, HTTPException
from app.models import LoginRequest, EventCreate
from app.auth import create_token, verify_token, security
from app.crud import get_user, get_events, create_event

app = FastAPI()


@app.post("/login")
def login(payload: LoginRequest):
    user = get_user(payload.username)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if payload.password != user["passwordHash"]:
        raise HTTPException(status_code=401, detail="Wrong password")

    token = create_token(user)
    return {"access_token": token, "token_type": "bearer"}


@app.get("/events")
def fetch_events(user=Depends(verify_token)):
    return get_events()


@app.post("/events")
def create_new_event(payload: EventCreate, user=Depends(verify_token)):
    create_event(payload.dict(), user["userId"])
    return {"message": "Event created successfully"}
