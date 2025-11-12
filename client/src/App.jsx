import React from "react";
import BugForm from "./components/BugForm";
import "./App.css";

function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-indigo-700 text-white text-center py-4 shadow-md">
        <h1 className="text-3xl font-bold">AI Bug Triage Dashboard</h1>
      </header>
      <main>
        <BugForm />
      </main>
    </div>
  );
}

export default App;
