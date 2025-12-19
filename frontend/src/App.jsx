import { Routes, Route, Navigate } from "react-router-dom";
import Login from "./pages/Login";
import Register from "./pages/Register";
import CalendarPage from "./pages/CalendarPage";

const isAuthenticated = () => {
  return localStorage.getItem("token") !== null;
};

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Login />} />
      <Route path="/register" element={<Register />} />

      <Route
        path="/calendar"
        element={
          isAuthenticated() ? <CalendarPage /> : <Navigate to="/" />
        }
      />
    </Routes>
  );
}
