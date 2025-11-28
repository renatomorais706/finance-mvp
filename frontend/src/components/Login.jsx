import { useState } from "react";

export default function Login({ onLogin }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [debug, setDebug] = useState("");

  async function handleLogin(e) {
    e.preventDefault();
    setLoading(true);
    setError("");
    setDebug("");

    try {
      const response = await fetch("http://localhost:8000/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
      });

      // tenta parsear JSON (pode falhar se backend responder diferente)
      let data;
      try {
        data = await response.json();
      } catch (err) {
        data = null;
      }

      // para debug rápido: guarda a resposta textual (útil no devtools)
      setDebug(JSON.stringify(data));

      if (!response.ok) {
        // pydantic / fastapi costuma devolver detail
        setError((data && (data.detail || data.message)) || "Erro ao fazer login");
        setLoading(false);
        return;
      }

      // vários projetos retornam access_token, token, ou apenas token
      const token =
        (data && (data.access_token || data.token || data.accessToken)) ||
        (typeof data === "string" ? data : null);

      if (!token) {
        setError("Resposta do servidor não contém token.");
        setLoading(false);
        return;
      }

      // salva token no localStorage
      localStorage.setItem("token", token);

      // chama callback do pai
      if (onLogin) onLogin(token);

    } catch (err) {
      setError("Falha ao conectar ao servidor");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ maxWidth: "420px", margin: "50px auto", fontFamily: "Arial" }}>
      <h2>Login</h2>
      <form onSubmit={handleLogin}>
        <label>Email:</label>
        <input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
          style={{ width: "100%", padding: "10px", marginBottom: "10px" }}
        />

        <label>Senha:</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
          style={{ width: "100%", padding: "10px", marginBottom: "10px" }}
        />

        {error && (
          <div style={{ color: "red", marginBottom: "10px" }}>
            {error}
          </div>
        )}

        <button
          type="submit"
          disabled={loading}
          style={{
            padding: "10px",
            width: "100%",
            background: "#007bff",
            color: "white",
            border: "none",
            cursor: "pointer"
          }}
        >
          {loading ? "Entrando..." : "Login"}
        </button>
      </form>

      {/* debug pequeno: mostra resposta do servidor */}
      {debug && (
        <pre style={{ marginTop: 12, fontSize: 12, color: "#333", background: "#fafafa", padding: 8 }}>
          Resposta do servidor (debug): {debug}
        </pre>
      )}
    </div>
  );
}
