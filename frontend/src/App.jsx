import { useEffect, useState } from "react";
import Login from "./login";

function App() {
  const [events, setEvents] = useState([]);
  const [message, setMessage] = useState("");
  const [loggedIn, setLoggedIn] = useState(!!localStorage.getItem("token"));

  const token = localStorage.getItem("token");

  const fetchEvents = async () => {
    try {
      const response = await fetch("http://127.0.0.1:8000/events", {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      const data = await response.json();

      if (response.ok) {
        setEvents(data);
        setMessage("");
      } else {
        setMessage("Unauthorized or no events");
      }
    } catch {
      setMessage("Backend server not reachable");
    }
  };

  useEffect(() => {
    if (loggedIn) fetchEvents();
  }, [loggedIn]);

  if (!loggedIn) {
    return <Login onLogin={() => setLoggedIn(true)} />;
  }

  return (
    <div style={{ padding: "30px" }}>
      <h2>📅 Centralized Calendar – Events</h2>

      {message && <p style={{ color: "red" }}>{message}</p>}

      <ul>
        {events.map((event) => (
          <li key={event.eventid}>
            <b>{event.title}</b> – {event.description}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
