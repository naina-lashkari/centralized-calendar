# app/db.py

# app/db.py
import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=CentralCalendarDB;"
    "Trusted_Connection=yes;"
)

@router.post("/")
def create_event(event: EventCreate, user=Depends(verify_token)):
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Events (title, description, start_time, end_time, created_by)
        VALUES (?, ?, ?, ?, ?)
    """, event.title, event.description, event.start_time, event.end_time, user["username"])

    conn.commit()

    return {"message": "Event saved in DB"}

@router.put("/{event_id}")
def update_event(event_id: int, event: EventCreate, user=Depends(verify_token)):
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Events
        SET title=?, description=?, start_time=?, end_time=?
        WHERE event_id=?
    """, event.title, event.description, event.start_time, event.end_time, event_id)

    conn.commit()

    return {"message": "Event updated in DB"}

@router.delete("/{event_id}")
def delete_event(event_id: int, user=Depends(verify_token)):
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Events WHERE event_id=?", event_id)
    conn.commit()

    return {"message": "Event deleted from DB"}

@router.get("/")
def get_events(user=Depends(verify_token)):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Events")

    rows = cursor.fetchall()

    return [
        {
            "eventId": r.event_id,
            "title": r.title,
            "description": r.description,
            "start_time": r.start_time,
            "end_time": r.end_time,
            "created_by": r.created_by
        }
        for r in rows
    ]

