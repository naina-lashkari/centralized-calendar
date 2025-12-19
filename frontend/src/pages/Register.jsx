import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Register() {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [role, setRole] = useState("");
    const navigate = useNavigate();

    const register = async () => {
        const res = await fetch("http://127.0.0.1:8000/auth/register", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username, password, role }),
        });

        if (res.ok) {
            alert("Registered successfully");
            navigate("/");
        } else {
            alert("Registration failed");
        }
    };

    return (
        <div>
            <h2>Register</h2>
            <input placeholder="Username" onChange={e => setUsername(e.target.value)} />
            <input type="password" placeholder="Password" onChange={e => setPassword(e.target.value)} />
            <input placeholder="Role (tester/dev/ba)" onChange={e => setRole(e.target.value)} />
            <button onClick={register}>Register</button>
        </div>
    );
}
