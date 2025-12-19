from pydantic import BaseModel
from datetime import datetime


class LoginRequest(BaseModel):
    username: str
    password: str


class RegisterRequest(BaseModel):
    username: str
    password: str
    role: str


class EventCreate(BaseModel):
    title: str
    description: str
    start_time: datetime
    end_time: datetime
