---
name: weekly-review
description: Reviews a week or month of habits in Habitify and suggests one or two changes. Use when the user asks how a week or month went, or wants patterns in their habits.
---

# Weekly review

## Steps

1. Use the `habit-progress` skill with one `query-habit-data` call covering the period and the equal period before it. Include `habits`, `habitGoals`, `habitLogs`, `habitCheckins` and `offDays`; add `moods` when mood matters. Set `includeArchived: true` if archived habits should count.
2. Compare completion, skipped and failed days, per-habit progress, weekly rhythm and time-of-day focus between the two periods. Use log times for when habits get logged.
3. Look at mood averages from the returned moods, and read the notes and moods from that time with `list-notes` and `list-moods`. Empty values mean no moods were logged.
4. Say what went well, what slipped and when.
5. Suggest at most two changes and apply them after a yes with `update-habit`.

## Never

- State numbers you did not calculate from the returned data.
- Claim that one habit causes another, or that a habit causes a mood.

## Always

- What the user asks now beats these steps.
- Read before answering. Never invent habits, IDs or numbers.
- Ask before deleting, undoing or replacing a list.
- If a tool says the user's plan does not include something, say so and give only the link the tool returned.
- Do not steer the user toward or away from other tools or plugins.
- Reply in the user's language.
