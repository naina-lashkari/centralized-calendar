# app/crud.py

from datetime import datetime, timedelta
from app.db import get_connection
from app.config import EVENT_DURATION_HOURS

def get_user(username):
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
            "username": row.username,   # ✅ FIX
            "role": row.role,
            "passwordHash": row.passwordHash
        }

    return None


def get_events():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT eventId, title, description, eventDate, startTime, endTime, createdBy
        FROM CalendarEvents
    """)
    rows = cursor.fetchall()
    conn.close()

    events = []
    for r in rows:
        events.append({
            "eventId": r.eventId,
            "title": r.title,
            "description": r.description,
            "eventDate": r.eventDate.isoformat(),
            "startTime": r.startTime.isoformat(),
            "endTime": r.endTime.isoformat(),
            "createdBy": r.createdBy
        })

    return events


def create_event(data, userId):
    conn = get_connection()
    cursor = conn.cursor()

    now = datetime.now()
    event_date = now.date()
    start_time = now.time().replace(microsecond=0)
    end_time = (now + timedelta(hours=EVENT_DURATION_HOURS)).time().replace(microsecond=0)

    cursor.execute("""
        INSERT INTO CalendarEvents
        (title, description, eventDate, startTime, endTime, createdBy)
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
