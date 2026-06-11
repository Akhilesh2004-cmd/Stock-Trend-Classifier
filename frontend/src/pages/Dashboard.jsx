import { useState } from "react";
import axios from "axios";

const API_BASE = "http://127.0.0.1:8000";

function Dashboard() {
  const [ticker, setTicker] = useState("");
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handlePredict = async () => {
    if (!ticker) {
      setError("Please enter a ticker symbol");
      return;
    }

    setLoading(true);
    setError("");
    setPrediction(null);

    try {
      const token = localStorage.getItem("token");

      const response = await axios.post(
        `${API_BASE}/predict/predict`,  // matches backend
        { ticker },
        {
          headers: {
            Authorization: `Bearer ${token}`,
            "Content-Type": "application/json"
          }
        }
      );

      setPrediction(response.data.trend);
    } catch (err) {
      console.error(err);
      setError(
        err.response?.data?.detail || "Failed to fetch prediction"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-br from-indigo-100 to-blue-200 p-4">
      <h1 className="text-3xl font-bold mb-6">📈 Stock Trend Classifier</h1>

      <input
        type="text"
        placeholder="Enter stock ticker (e.g. AAPL, TCS.NS)"
        value={ticker}
        onChange={(e) => setTicker(e.target.value)}
        className="w-full max-w-sm p-3 border rounded mb-4 focus:outline-none focus:ring-2 focus:ring-indigo-400"
      />

      <button
        onClick={handlePredict}
        disabled={loading}
        className="w-full max-w-sm bg-indigo-600 text-white py-3 rounded hover:bg-indigo-700 transition mb-4"
      >
        {loading ? "Predicting..." : "Predict Trend"}
      </button>

      {prediction && (
        <div className="bg-white p-4 rounded shadow text-center w-full max-w-sm">
          <h2 className="text-xl font-semibold">Prediction:</h2>
          <p className="text-2xl mt-2">{prediction}</p>
        </div>
      )}

      {error && (
        <p className="text-red-600 mt-4 text-center">{error}</p>
      )}
    </div>
  );
}

export default Dashboard;


