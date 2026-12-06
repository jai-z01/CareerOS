"use client";

import { useEffect, useState } from "react";

type ApiStatus = "checking" | "healthy" | "unavailable";

export default function Home() {
  const [apiStatus, setApiStatus] = useState<ApiStatus>("checking");

  useEffect(() => {
    const apiUrl =
      process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

    fetch(`${apiUrl}/api/v1/health`)
      .then((response) =>
        setApiStatus(response.ok ? "healthy" : "unavailable"),
      )
      .catch(() => setApiStatus("unavailable"));
  }, []);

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
      </div>
    </main>
  );
}
