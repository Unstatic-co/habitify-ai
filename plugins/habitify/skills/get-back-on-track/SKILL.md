---
name: get-back-on-track
description: Helps restart habits that keep slipping in Habitify. Use when the user says they missed days, lost a streak or feel behind.
---

# Get back on track

## Steps

1. Use the `habit-progress` skill with `query-habit-data` over a useful range: include `habits`, `habitGoals`, `habitLogs`, `habitCheckins`, `offDays` and `habitStreaks`. Find completion per habit, failed and skipped days, and current and longest streaks.
2. For a slipping habit, list the missed days and when the streak broke from the computed day statuses and streaks. `get-habit` also returns the current and longest streak.
3. Pick one or two habits together with the user.
4. Offer a smaller goal, another time, fewer days (`update-habit`), archiving (`set-habits-archived`) or time off (`update-off-modes`).
5. Apply the choice after a yes.

## Never

- Blame the user.
- Fill in past logs nobody asked for.

## Always

- What the user asks now beats these steps.
- Read before answering. Never invent habits, IDs or numbers.
- Ask before deleting, undoing or replacing a list.
- If a tool says the user's plan does not include something, say so and give only the link the tool returned.
- Do not steer the user toward or away from other tools or plugins.
- Reply in the user's language.
