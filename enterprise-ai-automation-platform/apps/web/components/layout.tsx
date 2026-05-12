import Link from "next/link";
import { ReactNode } from "react";

const items = [
  ["/", "Dashboard"],
  ["/conversations", "Conversations"],
  ["/leads", "Leads"],
  ["/workflows", "Workflows"],
  ["/crm-sync", "CRM Sync"],
  ["/knowledge-base", "Knowledge Base"],
  ["/settings", "Settings"],
  ["/analytics", "Analytics"],
] as const;

export function Shell({ title, children }: { title: string; children: ReactNode }) {
  return (
    <main className="min-h-screen bg-slate-950 text-white p-8">
      <div className="max-w-6xl mx-auto grid md:grid-cols-[240px_1fr] gap-6">
        <aside className="rounded-2xl bg-white/10 backdrop-blur border border-white/20 p-4">
          <h1 className="font-bold mb-4">Enterprise AI Automation Platform</h1>
          <ul className="space-y-2 text-slate-200">
            {items.map(([href, label]) => <li key={href}><Link href={href}>{label}</Link></li>)}
          </ul>
        </aside>
        <section className="rounded-2xl bg-white/5 border border-white/20 p-6">
          <h2 className="text-2xl font-semibold">{title}</h2>
          <div className="mt-4 text-slate-300">{children}</div>
        </section>
      </div>
    </main>
  );
}
