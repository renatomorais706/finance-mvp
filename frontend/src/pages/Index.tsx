import { useEffect, useState } from "react";
import axios from "axios";
import { PieChart, Pie, Cell, Tooltip, Legend } from "recharts";
import * as XLSX from "xlsx";
import { saveAs } from "file-saver";

const API_URL = import.meta.env.VITE_API_URL;

export default function Index() {
  const [transactions, setTransactions] = useState<any[]>([]);
  const [filtered, setFiltered] = useState<any[]>([]);
  const [filterType, setFilterType] = useState("all");

  useEffect(() => { fetchTransactions(); }, []);
  useEffect(() => { applyFilters(); }, [transactions, filterType]);

  function fetchTransactions() {
    const token = localStorage.getItem("token");

    axios.get(`${API_URL}/api/transactions/`, {
      headers: { Authorization: `Bearer ${token}` },
    })
    .then(res => setTransactions(res.data));
  }

  function applyFilters() {
    let data = [...transactions];
    if (filterType !== "all") data = data.filter(t => t.type === filterType);
    setFiltered(data);
  }

  function exportExcel() {
    const data = filtered.map(t => ({
      Valor: t.amount,
      Tipo: t.type,
      Categoria: t.category,
      Data: new Date(t.date).toLocaleDateString(),
      Descrição: t.description,
    }));

    const ws = XLSX.utils.json_to_sheet(data);
    const wb = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(wb, ws, "Transações");

    const buffer = XLSX.write(wb, { bookType: "xlsx", type: "array" });
    saveAs(new Blob([buffer]), "transacoes.xlsx");
  }

  const totalIncome = filtered.filter(t => t.type === "income").reduce((a, t) => a + t.amount, 0);
  const totalExpense = filtered.filter(t => t.type === "expense").reduce((a, t) => a + t.amount, 0);
  const balance = totalIncome - totalExpense;

  const summary = filtered.reduce((acc: any, t: any) => {
    if (!acc[t.category]) acc[t.category] = 0;
    acc[t.category] += t.amount;
    return acc;
  }, {});

  const chartData = Object.keys(summary).map(key => ({
    name: key,
    value: summary[key],
  }));

  const COLORS = ["#16a34a", "#dc2626", "#2563eb", "#f59e0b"];

  return (
    <div style={{ padding: 40 }}>
      <h1>Painel</h1>

      <button onClick={exportExcel}>Exportar Excel</button>

      <select value={filterType} onChange={(e) => setFilterType(e.target.value)}>
        <option value="all">Todos</option>
        <option value="income">Entradas</option>
        <option value="expense">Saídas</option>
      </select>

      <div style={{ display: "flex", gap: 20, marginTop: 20 }}>
        <div style={{ background: "#16a34a", color: "#fff", padding: 20 }}>
          Entradas: {totalIncome}
        </div>
        <div style={{ background: "#dc2626", color: "#fff", padding: 20 }}>
          Saídas: {totalExpense}
        </div>
        <div style={{ background: "#2563eb", color: "#fff", padding: 20 }}>
          Saldo: {balance}
        </div>
      </div>

      <PieChart width={400} height={300}>
        <Pie data={chartData} dataKey="value" nameKey="name" outerRadius={100}>
          {chartData.map((_, i) => (
            <Cell key={i} fill={COLORS[i % COLORS.length]} />
          ))}
        </Pie>
        <Tooltip />
        <Legend />
      </PieChart>

      <table style={{ width: "100%", marginTop: 20 }}>
        <thead>
          <tr>
            <th>Valor</th>
            <th>Tipo</th>
            <th>Categoria</th>
            <th>Data</th>
            <th>Descrição</th>
          </tr>
        </thead>
        <tbody>
          {filtered.map(t => (
            <tr key={t.id}>
              <td>{t.amount}</td>
              <td>{t.type}</td>
              <td>{t.category}</td>
              <td>{new Date(t.date).toLocaleDateString()}</td>
              <td>{t.description}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}