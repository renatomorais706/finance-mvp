import { useState, useEffect } from "react";
import Login from "./components/Login";

function App() {
  const [token, setToken] = useState(null);
  const [me, setMe] = useState(null);

  // Quando o app carrega, tenta buscar o token salvo
  useEffect(() => {
    const savedToken = localStorage.getItem("token");
    if (savedToken) {
      setToken(savedToken);
    }
  }, []);

  // quando token muda para algo válido, busca /api/auth/me para validar e mostrar info
  useEffect(() => {
    if (!token) {
      setMe(null);
      return;
    }

    async function fetchMe() {
      try {
        const res = await fetch("http://localhost:8000/api/auth/me", {
          method: "GET",
          headers: {
            "Authorization": `Bearer ${token}`
          }
        });
        if (!res.ok) {
          // token inválido ou expirado
          localStorage.removeItem("token");
          setToken(null);
          setMe(null);
          return;
        }
        const data = await res.json();
        setMe(data);
      } catch (err) {
        console.error("Erro ao buscar /me:", err);
      }
    }

    fetchMe();
  }, [token]);

  function handleLogin(accessToken) {
    // Atualiza o estado de login
    setToken(accessToken);
  }

  function handleLogout() {
    localStorage.removeItem("token");
    setToken(null);
    setMe(null);
  }

  // Se não tem token -> mostra tela de login
  if (!token) {
    return <Login onLogin={handleLogin} />;
  }

  // Se tem token -> mostra "área logada" (por enquanto algo simples)
  return (
    <div
      style={{
        maxWidth: "800px",
        margin: "50px auto",
        fontFamily: "Arial",
        padding: "20px",
        border: "1px solid #ddd",
        borderRadius: "8px"
      }}
    >
      <h2>Finance-MVP - Área logada</h2>
      {me ? (
        <>
          <p>Você está autenticado como <strong>{me.email}</strong> 🎉</p>
        </>
      ) : (
        <p>Autenticado (buscando perfil...)</p>
      )}

      <button
        onClick={handleLogout}
        style={{
          padding: "8px 16px",
          background: "#dc3545",
          color: "white",
          border: "none",
          borderRadius: "4px",
          cursor: "pointer",
          marginTop: "10px"
        }}
      >
        Sair
      </button>
    </div>
  );
}

export default App;
