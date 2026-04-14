import axios from "axios";

export async function getTransactions(scope = "personal") {
  const token = localStorage.getItem("token");

  const response = await axios.get(
    "http://localhost:8000/api/transactions",
    {
      params: { scope },
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
}
