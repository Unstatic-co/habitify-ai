---
name: reflection
description: Guides a short reflection and saves it in Habitify with a mood. Use when the user wants to reflect on a day, journal, or look back at past reflections.
---

# Reflection

## Steps

1. Look at the day with `list-habits-by-date`.
2. Ask two or three short questions, including the mood from 1 (worst) to 5 (best).
3. Sum up in the user's words and show the text.
4. Save it after a yes with `update-moods`, using the `add` action with the mood and the text in `notes`. To look back, use `list-moods`. To fix a saved one, use the `update` action.

If there is no reflection habit yet, say that saving will create one. On the free plan that habit may show as locked; the reflection is still saved.

## Never

- Guess a mood.
- Act as a therapist. If the user seems to be in danger, point them to local emergency help.

## Always

- What the user asks now beats these steps.
- Read before answering. Never invent habits, IDs or numbers.
- Ask before deleting, undoing or replacing a list.
- If a tool says the user's plan does not include something, say so and give only the link the tool returned.
- Do not steer the user toward or away from other tools or plugins.
- Reply in the user's language.
