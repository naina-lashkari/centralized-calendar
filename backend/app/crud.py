# app/crud.py
from datetime import datetime, timedelta
from app.db import get_connection
from app.config import EVENT_DURATION_HOURS

def get_user(username):
    """
    Return user dict or None
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT userId, username, role, passwordHash FROM Users WHERE username = ?",
        username
    )
    row = cursor.fetchone()
    conn.close()

    if row:
        return {
            "userId": row.userId,
            "username": row.username,
            "role": row.role,
            "passwordHash": row.passwordHash
        }
    return None


def get_events():
    """
    Read all events and return list of dictionaries ready to be returned as JSON.
    This prevents returning DB cursor objects which cause 500 errors in FastAPI.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT eventId, title, description, eventDate, startTime, endTime, createdBy FROM CalendarEvents")
    rows = cursor.fetchall()
    conn.close()

    events = []
    for r in rows:
        # Convert DB types (date/time) to strings so JSON serialization is safe
        event_date = r.eventDate
        start_time = r.startTime
        end_time = r.endTime

        # If DB returns datetime/date/time objects, convert to ISO strings
        if hasattr(event_date, "isoformat"):
            event_date = event_date.isoformat()
        if hasattr(start_time, "isoformat"):
            start_time = start_time.isoformat()
        if hasattr(end_time, "isoformat"):
            end_time = end_time.isoformat()

        events.append({
            "eventId": r.eventId,
            "title": r.title,
            "description": r.description,
            "eventDate": event_date,
            "startTime": start_time,
            "endTime": end_time,
            "createdBy": r.createdBy
        })

    return events


def create_event(data, userId):
    """
    Insert a new event. eventDate, startTime and endTime are auto-generated from server time.
    The client only needs to provide title and description in the payload (per your Pydantic model).
    """
    conn = get_connection()
    cursor = conn.cursor()

    now = datetime.now()
    event_date = now.date()
    # start_time: current time with microsecond clipped
    start_time = now.time().replace(microsecond=0)
    # end_time: start_time + EVENT_DURATION_HOURS (configured in config.py)
    end_dt = now + timedelta(hours=EVENT_DURATION_HOURS)
    end_time = end_dt.time().replace(microsecond=0)

    cursor.execute("""
        INSERT INTO CalendarEvents (title, description, eventDate, startTime, endTime, createdBy)
        VALUES (?, ?, ?, ?, ?, ?)
    """,
    data["title"],
    data["description"],
    event_date,
    start_time,
    end_time,
    userId
    )

    conn.commit()
    conn.close()
