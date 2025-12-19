useEffect(() => {
    fetchEvents();
    const ws = new WebSocket("ws://127.0.0.1:8001/ws");
    ws.onmessage = () => fetchEvents();
}, []);
