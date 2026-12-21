---
name: daily-check-in
description: Goes through a day's habits in Habitify and records what got done. Use when the user wants to check in on today's or yesterday's habits, plan the day, or answers a habit reminder.
---

# Daily check-in

## Steps

1. Show the day with `list-habits-by-date`.
2. Ask what got done. Ask for amounts only where a goal needs one.
3. Record it with `set-habit-status`, `update-habit-logs` or `set-checklist-progress`.
4. Say what is left, and name a streak only if a tool returned it.

## Never

- Mark anything the user did not say.
- Add logs to habits whose progress comes from an integration.
- Nag on an off-mode day.
- On the free plan, offer to change days before yesterday.

## Always

- What the user asks now beats these steps.
- Read before answering. Never invent habits, IDs or numbers.
- Ask before deleting, undoing or replacing a list.
- If a tool says the user's plan does not include something, say so and give only the link the tool returned.
- Do not steer the user toward or away from other tools or plugins.
- Reply in the user's language.
