import ResumeUpload from "./components/ResumeUpload";
import { useState, type FormEvent } from "react";
import { analyze, type AnalyzeResponse } from "./api/client";
import Results from "./components/Results";

const fields = [
  { id: "resume", label: "Resume", hint: "Paste your resume text", rows: 10 },
  { id: "job", label: "Job description", hint: "Paste the job description", rows: 7 },
] as const;

const sample = {
  resume: "Built FastAPI apps using Python, SQL and ML.",
  job: "Required: Python, SQL, Machine Learning, APIs, Power BI. LangChain is preferred.",
};

export default function App() {
  const [text, setText] = useState({ resume: "", job: "" });
  const [result, setResult] = useState<AnalyzeResponse | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const ready = text.resume.trim() !== "" && text.job.trim() !== "";

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);
    try {
      setResult(await analyze(text.resume, text.job));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="mx-auto max-w-6xl px-5 py-10">
      <h1 className="text-3xl font-semibold tracking-tight">Check your fit for a role</h1>
      <p className="mt-2 text-gray-500">
        See which of the job's skills your resume already shows.
        {import.meta.env.VITE_HISTORY === "off" && " Your text is sent to Groq, an AI service."}
      </p>

      <div className="mt-8 grid items-start gap-6 lg:grid-cols-2">
        <form
          onSubmit={handleSubmit}
          className="space-y-5 rounded-xl border border-gray-200 bg-white p-5 shadow-sm"
        >
          {fields.map((field) => (
            <div key={field.id}>
              <div className="flex items-baseline justify-between">
                <label htmlFor={field.id} className="text-sm font-semibold">
                  {field.label}
                </label>
                <span className="text-xs tabular-nums text-gray-500">
                  {text[field.id].length.toLocaleString()} / 20,000
                </span>
              </div>
              {field.id === "resume" && (
                <ResumeUpload onText={(resume) => setText((t) => ({ ...t, resume }))} />
              )}
              <textarea
                id={field.id}
                rows={field.rows}
                maxLength={20000}
                placeholder={field.hint}
                disabled={loading}
                value={text[field.id]}
                onChange={(e) => setText({ ...text, [field.id]: e.target.value })}
                className="mt-2 w-full rounded-lg border border-gray-300 p-3 text-sm leading-relaxed focus:outline-2 focus:outline-indigo-600 disabled:opacity-60"
              />
            </div>
          ))}
          <div className="flex items-center justify-between">
            <button
              type="button"
              onClick={() => setText(sample)}
              disabled={loading}
              className="text-sm font-medium text-indigo-700 hover:underline"
            >
              Use sample text
            </button>
            <button
              type="submit"
              disabled={!ready || loading}
              className="rounded-md bg-indigo-600 px-5 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-indigo-700 disabled:bg-gray-200 disabled:text-gray-500"
            >
              {loading ? "Analyzing…" : "Analyze resume"}
            </button>
          </div>
        </form>

        <section
          aria-live="polite"
          className="rounded-xl border border-gray-200 bg-white p-6 shadow-sm"
        >
          {result ? (
            <Results {...result} />
          ) : (
            <div className="py-16 text-center">
              <p className="font-semibold">
                {loading ? "Analyzing your resume…" : error ? "No result" : "Your results appear here"}
              </p>
              <p className={`mt-2 text-sm ${error ? "text-rose-700" : "text-gray-500"}`}>
                {loading
                  ? "The local model can take a while."
                  : error || "Add both texts, then select Analyze resume."}
              </p>
            </div>
          )}
        </section>
      </div>
    </main>
  );
}