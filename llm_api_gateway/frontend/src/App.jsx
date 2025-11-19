import { useState, useEffect } from "react";
import { motion } from "framer-motion";

export default function App() {
  const [prompt, setPrompt] = useState("");
  const [model, setModel] = useState("");
  const [models, setModels] = useState([]);
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);

  // Fetch installed models from backend
  useEffect(() => {
    async function fetchModels() {
      try {
        const res = await fetch("http://127.0.0.1:8000/api/models/");
        const data = await res.json();
        if (data.models && data.models.length > 0) {
          setModels(data.models);
          setModel(data.models[0]); // default to first model
        } else {
          setModels(["llama3.1:8b"]);
          setModel("llama3.1:8b");
        }
      } catch (err) {
        console.error("Failed to fetch models:", err);
        setModels(["llama3.1:8b"]);
        setModel("llama3.1:8b");
      }
    }
    fetchModels();
  }, []);

  const handleInfer = async () => {
    if (!prompt) return;

    setLoading(true);
    setResponse(null);

    try {
      const res = await fetch("http://127.0.0.1:8000/api/infer/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ model, prompt }),
      });

      if (!res.ok) {
        const errorData = await res.json();
        setResponse({ error: errorData.detail || "Server error" });
      } else {
        const data = await res.json();
        setResponse(data);
      }
    } catch (err) {
      setResponse({ error: "Server not reachable" });
    }

    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 to-black text-white p-8">
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-3xl mx-auto"
      >
        {/* BIG DASHBOARD HEADER */}
        <h1 className="text-6xl font-extrabold mb-6 text-center tracking-wide text-white">
          ⚡ LLM GATEWAY DASHBOARD
        </h1>

        <div className="bg-gray-800 p-6 rounded-2xl shadow-xl border border-gray-700">
          <label className="block mb-2 text-sm">Select Model</label>
          <select
            value={model}
            onChange={(e) => setModel(e.target.value)}
            className="w-full p-3 rounded-lg bg-gray-900 border border-gray-700 mb-4"
          >
            {models.map((m) => (
              <option key={m} value={m}>
                {m}
              </option>
            ))}
          </select>

          <label className="block mb-2 text-sm">Enter Prompt</label>
          <textarea
            className="w-full p-4 h-32 bg-gray-900 border border-gray-700 rounded-lg mb-4 resize-none"
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="Ask something..."
          ></textarea>

          <button
            onClick={handleInfer}
            className="w-full bg-blue-600 hover:bg-blue-700 p-3 rounded-xl text-lg font-semibold"
          >
            {loading ? "Generating..." : "Run Inference"}
          </button>
        </div>

        {response && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-gray-800 mt-6 p-6 rounded-2xl shadow-xl border border-gray-700"
          >
            <h2 className="text-xl font-bold mb-4">Response</h2>

            {response.error ? (
              <p className="text-red-400">{response.error}</p>
            ) : typeof response === "string" ? (
              // If response is a string, show each line vertically
              response.split("\n").map((line, idx) => (
                <p key={idx} className="text-gray-300 mb-2 p-2 bg-gray-900 rounded-lg">
                  {line}
                </p>
              ))
            ) : (
              // If response is an object, show each key-value pair vertically
              Object.entries(response).map(([key, value], idx) => (
                <div
                  key={idx}
                  className="mb-3 p-3 bg-gray-900 rounded-lg border border-gray-700"
                >
                  <span className="font-semibold text-gray-200">{key}:</span>{" "}
                  <span className="text-gray-300">{JSON.stringify(value)}</span>
                </div>
              ))
            )}
          </motion.div>
        )}
      </motion.div>
    </div>
  );
}
