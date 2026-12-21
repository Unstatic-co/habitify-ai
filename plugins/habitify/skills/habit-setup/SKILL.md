---
name: habit-setup
description: Turns a goal into a measurable habit in Habitify. Use when the user wants to start tracking something, build a routine, or has no habits yet.
---

# Habit setup

## Steps

1. Read the plan and the current habits with `get-account` and `list-habits`. Do not create a duplicate.
2. Ask only what is missing: what, how much, how often, when. Suggest at most three habits.
3. If progress should come from Apple Health, Health Connect, Screen Time, Strava, Fitbit or RescueTime, settle that before creating: a habit's source cannot be changed later.
4. Show the habits and create them after a yes with `create-habit`. For a routine, `update-areas` or `update-time-of-days` can group them.
5. Follow what the tool returns. If it gives a sign-in link, pass it on. If setup must finish on the phone, ask the user to open Habitify within the hour.

## Never

- Say a habit exists while its setup request is still waiting.
- On the free plan, create habits without first saying how many are usable (`get-account` returns the number).

## Always

- What the user asks now beats these steps.
- Read before answering. Never invent habits, IDs or numbers.
- Ask before deleting, undoing or replacing a list.
- If a tool says the user's plan does not include something, say so and give only the link the tool returned.
- Do not steer the user toward or away from other tools or plugins.
- Reply in the user's language.
