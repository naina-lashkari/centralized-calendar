from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class EventCreate(BaseModel):
    title: str
    description: str
