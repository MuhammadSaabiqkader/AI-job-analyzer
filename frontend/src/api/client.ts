export const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

export type Analysis = {
  required_skills: string[];
  matching_skills: string[];
  missing_skills: string[];
  matching_preferred: string[];
  missing_preferred: string[];
  match_percentage: number;
};

export type AnalyzeResponse = { analysis: Analysis; ai_answer: string };

export type HistoryRecord = {
  id: number;
  job_description: string;
  matching_skills: string[];
  missing_skills: string[];
  match_percentage: number;
  ai_answer: string;
  created_at: string;
};

export async function analyze(
  resume: string,
  job_description: string,
): Promise<AnalyzeResponse> {
  let response: Response;
  try {
    response = await fetch(`${API_URL}/analyze`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ resume, job_description }),
    });
  } catch {
    throw new Error("Cannot reach the server. Check that the backend is running.");
  }

  if (response.status === 422) {
    throw new Error("Fill in both boxes, up to 20,000 characters each.");
  }
  if (!response.ok) {
    throw new Error("The analysis failed. Check the backend terminal, then try again.");
  }
  return response.json();
}

export async function getHistory(): Promise<HistoryRecord[]> {
  const response = await fetch(`${API_URL}/history`);
  if (!response.ok) throw new Error("Could not load history.");
  return (await response.json()).history;
}