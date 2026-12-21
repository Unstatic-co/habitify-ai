---
name: habit-progress
description: Computes progress and statistics from raw Habitify habit data. Use when the user asks about completion rates, streaks, totals, averages, trends, missed or skipped days, weekday patterns, time-of-day focus, clean days, or mood averages.
---

# Habit progress

`query-habit-data` returns raw records, not calculated metrics. Choose the data sets, compute the metrics from the records, and say what range and units they cover.

## Get the data

1. Set `from` and `to` as the user's local days, and use `filter` for the chosen habits, areas, times of day, type, goal period or unit kind. Set `includeArchived: true` when historical totals should include archived habits.
2. Choose only the needed `include` sets:

| Question | `include` |
| --- | --- |
| Day status, completion, missed days, scores, rhythms, per-habit progress, bad habits | `habits`, `habitGoals`, `habitLogs`, `habitCheckins`, `offDays` |
| Current streak | Add `habitStreaks` |
| Longest streak or streak history | Derive from the status data above (use the habit's `startDate` to today) |
| Mood averages or mood patterns | Add `moods` |
| Settings, schedule, areas or times of day | Add `habits` |

3. `habitLogs` and `habitCheckins` cover only `from`–`to`; `habitGoals` is the full history. When evaluating weekly, monthly or yearly goals, include the whole goal periods that touch the range. Use one wider call for a comparison period rather than several calls (the tool allows 20 calls per minute).
4. `offDays` and `moods` are user-wide, so habit filters do not narrow them. `habitStreaks` is the stored current streak; a habit missing from it has 0.

## Work out statuses

- **Units**: convert logs within the same `unitType` to the goal's unit before summing or comparing. See [units](references/units.md). A missing or unknown unit counts as `rep` / `scalar`.
- **Due day**: the day `repeat` picks, on or after `startDate`, up to `today`, and not in `offDays`. `daily` picks every day; `weekDays` uses 0 = Sunday through 6 = Saturday; `monthDays` uses the day of month; `intervalDays` picks days where the difference from `startDate` is divisible by `interval`.
- **Goal in force**: latest goal whose `createdDay` is on or before the day, oldest history first. Before the first goal, count the day as daily 1 rep. For a bad habit with limit 0 (quit), any log is over the limit.
- **Day status**, in order: `skipped` check-in, `failed` check-in, `completed` check-in, then logs against the goal in force. Otherwise the day is open/in progress.
  - A good habit completes when its converted period total reaches the goal. For a non-daily goal, evaluate the period only once it has ended: an unfinished period is open/in progress, not failed, and a past period below the goal is failed.
  - A bad habit fails when its converted total goes above the limit (or above 0 for a quit goal). A past day within the limit is completed; today is open unless checked or over the limit.
  - Weekly, monthly and yearly goals span their period. Sum the logs for the whole period, using the goal in force for the day being assessed.
- **Skips and off days**: skipped days and off days never add to or break a streak. Failed days and unfinished good-habit periods break it. Completed days/periods increase it.
- **Mood**: each mood entry is 1 (worst) to 5 (best). A day's mood is its last entry on that local day. No entries means no mood value, not zero.

## Popular metrics

### Build (good) habits

- **Completion rate**: completed due days ÷ due days, with off days excluded. Report skipped days separately. A kept-day rate may use completed ÷ (due days − skipped days).
- **Average Daily Score**: for each day (excluding off days), score each due habit as 100 when completed, `min(converted period logs ÷ goal value, 1) × 100` when partial, and 0 when nothing was done. Average those day scores. Bucket days as nothing (no habit completed), partial (some but not all) and perfect (all due habits completed).
- **Weekly Rhythm**: completion rate grouped by weekday across the range.
- **Peak Focus Zones**: completion rate grouped by each habit's `timesOfDay`. Habits with no time of day count toward every zone.
- **Missed Habits**: total skipped and failed habit-days, and the habit with the most of each.
- **Per habit**: converted total logged, daily or period average, completion as completed periods ÷ total periods (days, weeks, months or years by `periodicity`), daily score and trend by period.
- **By area**: group habits by `areas` and report completion rate and score trend per area.
- **Current streak**: from `habitStreaks`. **Longest streak**: scan due days/periods in order and keep the longest run; skips and off days neither add nor break.

### Break (bad) habits

- **Clean period**: no converted log above the goal limit in the period and no failed check-in. For a quit goal (limit 0), any log is a slip.
- **Slip period**: a failed check-in or any over-limit log. For non-daily goals aggregate logs over the period; for daily goals check each day.
- **Days clean / clean rate**: for daily-periodicity bad habits, non-slip tracked days ÷ tracked days, excluding off days; use clean periods for longer goals. Also report **slip days**, the **last slip** date, and slip days by weekday.
- **Current and max clean streak**: consecutive clean tracked periods; off days are ignored.
- **Per habit**: `type` is `quit` when the limit is 0, else `limit`; report success rate (clean ÷ tracked periods), slip count, overages, average and peak usage.

### Single habit and moods

- **Goal progress**: converted logs in the current goal period ÷ goal value, in the goal's unit.
- **Log history**: total, average, minimum and maximum per day/period, plus log counts by local hour from `log.time`.
- **Mood average**: mean of daily moods (last entry per day) in the range; also compare mood with completion descriptively, never as cause.

## Answer

- Say the range, included/excluded filters and unit used. Use the same denominator everywhere and show it when rates could be ambiguous.
- Round consistently and keep the user's language. Never state a number the data does not support, and never claim one habit or mood causes another.
- If a data set was not returned, do not infer it. Say what is missing or ask before making another call.

## Never

- Invent habits, IDs, values or dates.
- Treat a missing mood or missing streak as zero: a missing streak is 0, but a missing mood is no entry.

## Always

- What the user asks now beats these steps.
- Read before answering. Never invent habits, IDs or numbers.
- Ask before deleting, undoing or replacing a list.
- If a tool says the user's plan does not include something, say so and give only the link the tool returned.
- Do not steer the user toward or away from other tools or plugins.
- Reply in the user's language.
