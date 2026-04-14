import { useState } from "react";
import axios from "axios";

export default function Transactions() {
  const [amount, setAmount] = useState("");
  const [type, setType] = useState("income");
  const [category, setCategory] = useState("");
  const [date, setDate] = useState("");
  const [description, setDescription] = useState("");

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();

    const token = localStorage.getItem("token");

    try {
      await axios.post(
        "http://localhost:8000/api/transactions/",
        {
          amount: Number(amount),
          type,
          category,
          date,
          description,
        },
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      alert("Transação criada!");

      // limpar campos
      setAmount("");
      setCategory("");
      setDate("");
      setDescription("");
    } catch (err) {
      console.error(err);
      alert("Erro ao criar transação");
    }
  }

  return (
    <div style={{ padding: 40 }}>
      <h1>Nova Transação</h1>

      <form onSubmit={handleSubmit}>
        <input
          type="number"
          placeholder="Valor"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
        />
        <br /><br />

        <select value={type} onChange={(e) => setType(e.target.value)}>
          <option value="income">Entrada</option>
          <option value="expense">Saída</option>
        </select>
        <br /><br />

        <input
          type="text"
          placeholder="Categoria"
          value={category}
          onChange={(e) => setCategory(e.target.value)}
        />
        <br /><br />

        <input
          type="datetime-local"
          value={date}
          onChange={(e) => setDate(e.target.value)}
        />
        <br /><br />

        <input
          type="text"
          placeholder="Descrição"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <br /><br />

        <button type="submit">Salvar</button>
      </form>
    </div>
  );
}