from fastapi import APIRouter, Depends, HTTPException
from app.auth_utils import verify_token
from app.db import get_connection
from app.models import EventCreate
from datetime import datetime

router = APIRouter(prefix="/events", tags=["Events"])


@router.post("/")
def create_event(event: EventCreate, user=Depends(verify_token)):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO CalendarEvents
            (title, description, eventDate, startTime, endTime, createdBy)
            VALUES (?, ?, ?, ?, ?, ?)
        """,
        event.title,
        event.description,
        datetime.utcnow().date(),   # 👈 IMPORTANT FIX
        event.start_time,
        event.end_time,
        user["username"]
        )

        conn.commit()

        cursor.execute("SELECT TOP 1 * FROM CalendarEvents ORDER BY eventId DESC")
        row = cursor.fetchone()

        return {
            "eventId": row.eventId,
            "title": row.title,
            "description": row.description,
            "eventDate": row.eventDate,
            "start_time": row.startTime,
            "end_time": row.endTime,
            "created_by": row.createdBy
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
