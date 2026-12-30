import { useEffect, useState } from "react";
import { getHistory, type HistoryRecord } from "../api/client";

export default function History() {
  const [records, setRecords] = useState<HistoryRecord[] | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    getHistory()
      .then(setRecords)
      .catch(() => setError("Could not load history. Check that the backend is running."));
  }, []);

  return (
    <main className="mx-auto max-w-5xl px-5 py-10">
      <h1 className="text-3xl font-bold tracking-tight">History</h1>
      <p className="mt-2 text-slate-600">Your 20 most recent analyses.</p>

      {error && <p role="alert" className="mt-6 text-rose-800">{error}</p>}
      {!error && !records && <p role="status" className="mt-6">Loading…</p>}
      {records?.length === 0 && (
        <p className="mt-6">No analyses yet. Run one from the Analyze tab.</p>
      )}

      <ul className="mt-6 divide-y divide-slate-200 border-y border-slate-200">
        {records?.map((record) => {
          const scored = record.matching_skills.length + record.missing_skills.length > 0;
          return (
            <li key={record.id}>
              <details className="py-4">
                <summary className="cursor-pointer">
                  <span className="font-semibold">
                    {scored ? `${record.match_percentage}% match` : "No score"}
                  </span>
                  <span className="ml-3 text-sm text-slate-500">
                    {new Date(record.created_at).toLocaleString()}
                  </span>
                  <span className="mt-1 block truncate text-slate-600">
                    {record.job_description}
                  </span>
                </summary>
                <dl className="mt-3 space-y-2">
                  <div>
                    <dt className="text-sm font-semibold">Required: matched</dt>
                    <dd>{record.matching_skills.join(", ") || "None"}</dd>
                  </div>
                  <div>
                    <dt className="text-sm font-semibold">Required: missing</dt>
                    <dd>{record.missing_skills.join(", ") || "None"}</dd>
                  </div>
                  <div>
                    <dt className="text-sm font-semibold">AI explanation</dt>
                    <dd className="max-w-prose whitespace-pre-wrap">{record.ai_answer}</dd>
                  </div>
                </dl>
              </details>
            </li>
          );
        })}
      </ul>
    </main>
  );
}