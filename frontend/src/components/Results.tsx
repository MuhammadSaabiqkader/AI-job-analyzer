import type { AnalyzeResponse } from "../api/client";

function Rows({ title, matched, missing }: { title: string; matched: string[]; missing: string[] }) {
  if (matched.length + missing.length === 0) return null;
  const rows = [
    ...matched.map((skill) => ({ skill, found: true })),
    ...missing.map((skill) => ({ skill, found: false })),
  ];
  return (
    <div className="mt-6">
      <h3 className="text-sm font-semibold">{title}</h3>
      <ul className="mt-2 divide-y divide-gray-100 border-y border-gray-100">
        {rows.map(({ skill, found }) => (
          <li key={skill} className="flex justify-between py-2.5 text-sm">
            <span>{skill}</span>
            <span className={found ? "text-emerald-700" : "font-medium text-rose-700"}>
              {found ? "✓ In resume" : "✕ Not found"}
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default function Results({ analysis, ai_answer }: AnalyzeResponse) {
  const total = analysis.required_skills.length;

  return (
    <div>
      {total === 0 ? (
        <h2 className="font-semibold">No required skills were recognised in this job description</h2>
      ) : (
        <>
          <h2 className="text-sm text-gray-500">Required skill match</h2>
          <p className="mt-1 flex items-baseline gap-3">
            <span className="text-5xl font-semibold tracking-tight tabular-nums">
              {analysis.match_percentage}%
            </span>
            <span className="text-sm text-gray-500">
              {analysis.matching_skills.length} of {total} skills
            </span>
          </p>
          <div aria-hidden="true" className="mt-4 h-2 overflow-hidden rounded-full bg-gray-100">
            <div
              className="h-full bg-indigo-600"
              style={{ width: `${analysis.match_percentage}%` }}
            />
          </div>
        </>
      )}
      <Rows title="Required" matched={analysis.matching_skills} missing={analysis.missing_skills} />
      <Rows title="Preferred" matched={analysis.matching_preferred} missing={analysis.missing_preferred} />
      <h3 className="mt-6 text-sm font-semibold">AI explanation</h3>
      <p className="mt-2 whitespace-pre-wrap text-sm leading-relaxed text-gray-600">{ai_answer}</p>
    </div>
  );
}