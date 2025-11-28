import React, { useState } from "react";

export default function Upload({ token }) {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");

  async function getPresign(filename) {
    const res = await fetch(`${process.env.REACT_APP_API_URL || "http://localhost:8000"}/api/upload/presign?filename=${encodeURIComponent(filename)}`, {
      method: "POST",
      headers: { Authorization: `Bearer ${token}` },
    });
    return res.json();
  }

  async function handleUpload() {
    if (!file) return;
    setStatus("Pedindo presigned URL...");
    const presign = await getPresign(file.name);
    setStatus("Fazendo PUT no GCS...");
    // PUT direto na URL assinada
    const put = await fetch(presign.uploadUrl, { method: "PUT", body: file, headers: { "Content-Type": "application/octet-stream" } });
    if (!put.ok) {
      setStatus("Upload falhou");
      return;
    }
    setStatus("Notificando backend...");
    await fetch(`${process.env.REACT_APP_API_URL || "http://localhost:8000"}/api/upload/notify`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: `Bearer ${token}` },
      body: JSON.stringify({ comprovante_id: presign.comprovante_id, gcs_key: presign.gcs_key }),
    });
    setStatus("Enviado!");
  }

  return (
    <div style={{ maxWidth: 640, margin: "0 auto", background: "#fff", padding: 20, borderRadius: 6 }}>
      <h2>Upload de Comprovante</h2>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload} style={{ display: "block", marginTop: 12 }}>Enviar</button>
      <p>{status}</p>
    </div>
  );
}
