// Phase 0 placeholder. Phase 4 replaces this with login, dashboard, conversations and inbox.
const sections = [
  "Dashboard",
  "AI Settings",
  "Knowledge Base",
  "WhatsApp",
  "Customers",
  "Conversations",
  "Human Inbox",
  "Shopify Orders",
  "Automation",
  "Team Management",
];

export default function Home() {
  return (
    <main style={{ maxWidth: 760, margin: "48px auto", padding: "0 16px" }}>
      <h1>RelayChat portal</h1>
      <p>Backend API: {process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"}</p>
      <h2>Planned sections</h2>
      <ul>
        {sections.map((s) => (
          <li key={s}>{s}</li>
        ))}
      </ul>
    </main>
  );
}
