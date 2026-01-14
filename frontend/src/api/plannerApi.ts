const BASE = "http://127.0.0.1:8000";

export async function generatePlan(goal: string) {
  console.log("[API] POST /plans/");

  const res = await fetch(`${BASE}/plans/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ goal }),
  });

  if (!res.ok) {
    throw new Error(await res.text());
  }

  return res.json();
}

export async function modifyPlan(
  original_plan: string,
  instruction: string
) {
  console.log("[API] POST /plans/modify");

  const res = await fetch(`${BASE}/plans/modify`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      original_plan,
      instruction,
    }),
  });

  if (!res.ok) {
    throw new Error(await res.text());
  }

  return res.json();
}
