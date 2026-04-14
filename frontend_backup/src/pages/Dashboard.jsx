import { useEffect, useState } from "react";
import { getTransactions } from "../services/transactions";

export default function Dashboard({ onLogout }) {
  const [transactions, setTransactions] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    getTransactions("personal")
      .then((data) => {
        console.log("TRANSACTIONS 👉", data);
        setTransactions(data);
      })
      .catch((err) => {
        console.error("ERRO 👉", err);
        setError("Erro ao carregar dinheiro");
      });
  }, []);

  if (error) {
    return (
      <div style={{ padding: 40 }}>
        <p style={{ color: "red" }}>{error}</p>
        <button onClick={onLogout}>Sair</button>
      </div>
    );
  }

  if (transactions === null) {
    return <p style={{ padding: 40 }}>Carregando transações...</p>;
  }

  return (
    <div style={{ padding: 40 }}>
      <h1>Dashboard</h1>

      <button onClick={onLogout} style={{ marginBottom: 20 }}>
        Sair
      </button>

      {transactions.length === 0 ? (
        <p>Nenhuma transação encontrada.</p>
      ) : (
        <pre>{JSON.stringify(transactions, null, 2)}</pre>
      )}
    </div>
  );
}
