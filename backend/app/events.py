from fastapi import APIRouter, Depends, HTTPException
from app.models import EventCreate
from app.auth_utils import verify_token
from datetime import datetime

router = APIRouter(prefix="/events", tags=["Events"])

EVENTS = []
EVENT_ID_COUNTER = 1


@router.get("/")
def get_events(user=Depends(verify_token)):
    return EVENTS


@router.post("/")
def create_event(event: EventCreate, user=Depends(verify_token)):
    global EVENT_ID_COUNTER

    event_data = {
        "eventId": EVENT_ID_COUNTER,
        "title": event.title,
        "description": event.description,
        "start_time": event.start_time,
        "end_time": event.end_time,
        "created_by": user["username"],
        "created_at": datetime.utcnow()
    }

    EVENTS.append(event_data)
    EVENT_ID_COUNTER += 1

    return event_data


@router.put("/{event_id}")
def update_event(event_id: int, event: EventCreate, user=Depends(verify_token)):
    for e in EVENTS:
        if e["eventId"] == event_id:
            e["title"] = event.title
            e["description"] = event.description
            e["start_time"] = event.start_time
            e["end_time"] = event.end_time
            return e

    raise HTTPException(status_code=404, detail="Event not found")


@router.delete("/{event_id}")
def delete_event(event_id: int, user=Depends(verify_token)):
    global EVENTS
    EVENTS = [e for e in EVENTS if e["eventId"] != event_id]
    return {"message": "Event deleted"}
