import React, { useState } from "react";
import axios from "axios";

const BugForm = () => {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [prediction, setPrediction] = useState(null);
  const [duplicate, setDuplicate] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const BACKEND_URL = "http://127.0.0.1:8000";

  const handlePredict = async (e) => {
    e.preventDefault();
    setError("");
    setPrediction(null);
    setDuplicate(null);

    if (!title || !description) {
      setError("Please fill out both fields.");
      return;
    }

    try {
      setLoading(true);

      // 1️⃣ Predict priority & category
      const predictRes = await axios.post(`${BACKEND_URL}/triage/predict`, {
        title,
        description,
      });
      setPrediction(predictRes.data);

      // 2️⃣ Check for duplicates
      const duplicateRes = await axios.post(`${BACKEND_URL}/triage/duplicate`, {
        title,
        description,
      });
      setDuplicate(duplicateRes.data);
    } catch (err) {
      console.error(err);
      setError("Error connecting to backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-xl mx-auto bg-white shadow-md rounded-xl p-6 mt-10">
      <h2 className="text-2xl font-bold mb-4 text-gray-800">
        🐞 Bug Triage Prediction
      </h2>

      <form onSubmit={handlePredict}>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Title
          </label>
          <input
            type="text"
            className="w-full border rounded-md px-3 py-2 focus:outline-none focus:ring focus:ring-indigo-300"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            placeholder="e.g. App crashes when saving"
          />
        </div>

        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Description
          </label>
          <textarea
            className="w-full border rounded-md px-3 py-2 focus:outline-none focus:ring focus:ring-indigo-300"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Steps to reproduce..."
            rows="4"
          />
        </div>

        <button
          type="submit"
          className="w-full bg-indigo-600 text-white font-medium py-2 rounded-md hover:bg-indigo-700"
          disabled={loading}
        >
          {loading ? "Analyzing..." : "Analyze Bug"}
        </button>
      </form>

      {error && <p className="text-red-600 mt-3">{error}</p>}

      {prediction && (
        <div className="mt-6 border-t pt-4">
          <h3 className="text-lg font-semibold text-gray-800 mb-2">
            🧠 ML Prediction Results
          </h3>
          <p>
            <strong>Priority:</strong>{" "}
            <span className="text-indigo-700">{prediction.predicted_priority}</span>
          </p>
          <p>
            <strong>Category:</strong>{" "}
            <span className="text-indigo-700">{prediction.predicted_category}</span>
          </p>
        </div>
      )}

      {duplicate && (
        <div
          className={`mt-4 p-3 rounded-md ${
            duplicate.duplicate ? "bg-yellow-100 border-l-4 border-yellow-500" : "bg-green-50"
          }`}
        >
          {duplicate.duplicate ? (
            <p className="text-yellow-800">
              ⚠️ A similar issue already exists in the system (ID:{" "}
              <strong>{duplicate.duplicate_id}</strong>).
            </p>
          ) : (
            <p className="text-green-700">✅ No duplicate found. You can proceed safely.</p>
          )}
        </div>
      )}
    </div>
  );
};

export default BugForm;
