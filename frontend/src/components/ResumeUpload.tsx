
import { useState, type ChangeEvent } from "react";

export default function ResumeUpload({
  onText,
}: {
  onText: (text: string) => void;
}) {
  const [status, setStatus] = useState("");

  async function handleFile(event: ChangeEvent<HTMLInputElement>) {
    const input = event.target;
    const file = input.files?.[0];

    if (!file) return;

    setStatus("Reading file…");

    const body = new FormData();
    body.append("file", file);

    try {
      const response = await fetch("/extract", {
        method: "POST",
        body,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Upload failed.");
      }

      onText(data.text);
      setStatus("Text added below. Check it before analyzing.");
    } catch (error) {
      setStatus(
        error instanceof Error ? error.message : "Upload failed."
      );
    }

    input.value = "";
  }

  return (
    <div className="mt-2">
      <input
        type="file"
        accept=".pdf,.docx"
        aria-label="Upload resume (PDF or DOCX)"
        onChange={handleFile}
        className="text-sm file:mr-3 file:rounded-md file:border file:border-gray-300 file:bg-white file:px-3 file:py-1.5 file:font-medium"
      />

      <p role="status" className="mt-1 text-xs text-gray-500">
        {status}
      </p>
    </div>
  );
}
