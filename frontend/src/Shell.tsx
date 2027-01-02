import { useState } from "react";
import App from "./App";
import History from "./components/History";

export default function Shell() {
  const [tab, setTab] = useState<"Analyze" | "History">("Analyze");

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900 antialiased">
      <header className="border-b border-gray-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-5">
          <p className="font-semibold tracking-tight">AI Job Analyzer</p>
          <nav className="flex gap-6">
            {(["Analyze", "History"] as const).filter((n) => n === "Analyze" || import.meta.env.VITE_HISTORY !== "off").map((name) => (
              <button
                key={name}
                onClick={() => setTab(name)}
                aria-current={tab === name ? "page" : undefined}
                className={`border-b-2 py-4 text-sm font-medium transition-colors ${
                  tab === name
                    ? "border-indigo-600 text-gray-900"
                    : "border-transparent text-gray-500 hover:text-gray-900"
                }`}
              >
                {name}
              </button>
            ))}
          </nav>
        </div>
      </header>
      <div hidden={tab !== "Analyze"}>
        <App />
      </div>
      {tab === "History" && <History />}
    </div>
  );
}