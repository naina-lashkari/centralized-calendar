import FullCalendar from "@fullcalendar/react";
import dayGridPlugin from "@fullcalendar/daygrid";
import { useEffect, useState } from "react";

export default function CalendarPage() {
    const [events, setEvents] = useState([]);
    const token = localStorage.getItem("token");

    const loadEvents = async () => {
        const res = await fetch("http://127.0.0.1:8000/events", {
            headers: {
                Authorization: `Bearer ${token}`,
            },
        });
        const data = await res.json();
        setEvents(data);
    };

    const addEvent = async () => {
        const title = prompt("Event title");

        await fetch("http://127.0.0.1:8000/events", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({ title }),
        });

        loadEvents();
    };

    useEffect(() => {
        loadEvents();
    }, []);

    return (
        <div>
            <h2>Centralized Calendar</h2>
            <button onClick={addEvent}>Add Event</button>

            <FullCalendar
                plugins={[dayGridPlugin]}
                initialView="dayGridMonth"
                events={events.map((e) => ({
                    title: e.title,
                    date: e.created_at,
                }))}
            />
        </div>
    );
}
