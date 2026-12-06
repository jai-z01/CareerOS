"use client";

import { useEffect, useState } from "react";

type ApiStatus = "checking" | "healthy" | "unavailable";

export default function Home() {
  const [apiStatus, setApiStatus] = useState<ApiStatus>("checking");
  const [uploadStatus, setUploadStatus] = useState("");
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  useEffect(() => {
    const apiUrl =
      process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

    fetch(`${apiUrl}/api/v1/health`)
      .then((response) =>
        setApiStatus(response.ok ? "healthy" : "unavailable"),
      )
      .catch(() => setApiStatus("unavailable"));
  }, []);

  async function uploadDocument() {
    if (!selectedFile) {
      setUploadStatus("Select a PDF, DOCX, or TXT file first.");
      return;
    }

    const apiUrl =
      process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";
    const formData = new FormData();
    formData.append("file", selectedFile);

    setUploadStatus("Uploading...");
    try {
      const response = await fetch(`${apiUrl}/api/v1/career/documents`, {
        method: "POST",
        body: formData,
      });
      if (!response.ok) {
        const body = await response.json();
        throw new Error(body.detail ?? "Upload failed");
      }
      setUploadStatus("Document uploaded and text extracted.");
      setSelectedFile(null);
    } catch (error) {
      setUploadStatus(
        error instanceof Error ? error.message : "Upload failed",
      );
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100">
      <div className="mx-auto max-w-6xl px-6 py-10">
        <header className="flex items-center justify-between border-b border-slate-800 pb-6">
          <div>
            <p className="text-sm font-medium text-blue-400">CareerOS</p>
            <h1 className="mt-1 text-3xl font-semibold">Career workspace</h1>
          </div>
          <div className="rounded-full border border-slate-700 px-4 py-2 text-sm">
            API:{" "}
            <span
              className={
                apiStatus === "healthy" ? "text-emerald-400" : "text-amber-400"
              }
            >
              {apiStatus}
            </span>
          </div>
        </header>

        <section className="grid gap-4 pt-8 md:grid-cols-2 lg:grid-cols-4">
          {[
            ["Career profile", "Upload and verify your background"],
            ["Opportunities", "Analyze roles and requirements"],
            ["Applications", "Track progress and follow-ups"],
            ["Outreach", "Prepare approved messages"],
          ].map(([title, description]) => (
            <article
              key={title}
              className="rounded-xl border border-slate-800 bg-slate-900 p-5"
            >
              <h2 className="font-semibold">{title}</h2>
              <p className="mt-2 text-sm text-slate-400">{description}</p>
            </article>
          ))}
        </section>

        <section className="mt-8 rounded-xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Upload career document</h2>
          <p className="mt-2 text-sm text-slate-400">
            Upload a resume or supporting career document. PDF, DOCX, and TXT
            files up to 10 MB are supported.
          </p>
          <div className="mt-5 flex flex-wrap items-center gap-3">
            <input
              type="file"
              accept=".pdf,.docx,.txt,application/pdf,text/plain"
              onChange={(event) =>
                setSelectedFile(event.target.files?.[0] ?? null)
              }
              className="block max-w-full text-sm text-slate-300 file:mr-4 file:rounded-md file:border-0 file:bg-blue-600 file:px-4 file:py-2 file:text-sm file:font-semibold file:text-white"
            />
            <button
              type="button"
              onClick={uploadDocument}
              className="rounded-md bg-blue-600 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-500"
            >
              Upload
            </button>
          </div>
          {uploadStatus && (
            <p className="mt-4 text-sm text-slate-300">{uploadStatus}</p>
          )}
        </section>
      </div>
    </main>
  );
}
