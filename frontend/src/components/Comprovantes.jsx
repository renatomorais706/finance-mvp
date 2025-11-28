import { useEffect, useState } from "react";

export default function Comprovantes() {
  const [comps, setComps] = useState([]);
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const token = localStorage.getItem("token");

  useEffect(() => {
    async function load() {
      if (!token) return;
      try {
        const res = await fetch("http://localhost:8000/api/comprovantes/", {
          headers: { Authorization: "Bearer " + token }
        });
        if (!res.ok) return;
        const data = await res.json();
        setComps(data);
      } catch (e) {
        console.error(e);
      }
    }
    load();
  }, [token]);

  async function handleUpload(e) {
    e.preventDefault();
    if (!file) return alert("Escolha um arquivo");
    setLoading(true);

    const form = new FormData();
    form.append("file", file);

    try {
      const res = await fetch("http://localhost:8000/api/comprovantes/", {
        method: "POST",
        headers: { Authorization: "Bearer " + token },
        body: form
      });

      if (!res.ok) {
        const err = await res.json().catch(()=>({detail:"Erro"}));
        alert(err.detail || "Falha ao enviar");
        setLoading(false);
        return;
      }

      const created = await res.json();
      setComps(prev => [created, ...prev]);
      setFile(null);
      document.getElementById("comprovante-file").value = "";
    } catch (err) {
      console.error(err);
      alert("Falha ao conectar");
    }
    setLoading(false);
  }

  return (
    <div style={{ maxWidth: 800, margin: "20px auto", fontFamily: "Arial" }}>
      <h3>Comprovantes</h3>

      <form onSubmit={handleUpload} style={{ marginBottom: 20 }}>
        <input id="comprovante-file" type="file" onChange={(e) => setFile(e.target.files[0])} />
        <button type="submit" disabled={loading} style={{ marginLeft: 10 }}>
          {loading ? "Enviando..." : "Enviar"}
        </button>
      </form>

      <div>
        {comps.length === 0 && <div>Nenhum comprovante</div>}
        {comps.map(c => (
          <div key={c.id} style={{ padding: 10, borderBottom: "1px solid #ddd" }}>
            <div><strong>ID:</strong> {c.id}</div>
            <div><strong>Status:</strong> {c.status}</div>
            <div>
              <strong>Arquivo:</strong>{" "}
              {c.arquivo_url ? (
                <a href={"http://localhost:8000" + c.arquivo_url} target="_blank" rel="noreferrer">Abrir</a>
              ) : "—"}
            </div>
            <div style={{ fontSize: 12, color: "#666" }}>{c.created_at}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
