# Habitify

Use your [Habitify](https://www.habitify.me) habits from an AI chat.

## What it does

Six skills on top of the Habitify MCP server:

| Skill | Try saying |
| --- | --- |
| `habit-setup` | "Help me read more" |
| `daily-check-in` | "Check in on today's habits" |
| `habit-progress` | "How are my habits going this month?" |
| `weekly-review` | "How was my week?" |
| `reflection` | "Help me reflect on today" |
| `get-back-on-track` | "Help me get back on track" |

## How to use it

In Claude Code:

```
/plugin install habitify --marketplace Unstatic-co/habitify-ai
```

Other apps: see the [list](https://github.com/Unstatic-co/habitify-ai#add-it).

Install the plugin, then sign in with your Habitify account when your AI app asks. The same limits apply as in the Habitify apps.

## What data it sends

Your AI app sends your requests to the Habitify server at `https://mcp.habitify.me/mcp`. The server reads and changes the habit data in your account, including habits, goals, logs, check-ins, notes, moods, reflections, areas, times of day, checklists, off modes, account plan, and connected integrations, and returns it to the AI app. When you ask a help question, the server sends only the topic and language to Habitify's public help search at `docs.habitify.me`. The AI app's own privacy terms apply to what it receives.

[Documentation](https://docs.habitify.me/habitify-mcp) · [Privacy policy](https://www.habitify.me/privacy-policy) · [Terms of use](https://www.habitify.me/terms-of-use)
