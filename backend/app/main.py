from fastapi import FastAPI, WebSocket
from app.auth import router as auth_router
from app.events import router as events_router
from app.websocket_manager import connect

app = FastAPI()

app.include_router(auth_router)
app.include_router(events_router)

@app.get("/")
def root():
    return {"status": "Backend running"}

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await connect(ws)
    while True:
        await ws.receive_text()
