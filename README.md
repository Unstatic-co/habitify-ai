# Habitify for AI apps

The Habitify plugin. See [plugins/habitify](plugins/habitify) for what it does and what data it sends.

## Add it

| App | How |
| --- | --- |
| Claude chat and Cowork | Customize > Plugins > Add > Add marketplace, then `Unstatic-co/habitify-ai` |
| Claude Code | `claude plugin marketplace add Unstatic-co/habitify-ai` |
| ChatGPT desktop app (Work, Codex) | `codex plugin marketplace add Unstatic-co/habitify-ai`, then install from the Plugins Directory |
| GitHub Copilot CLI | `copilot plugin marketplace add Unstatic-co/habitify-ai` |
| VS Code | Add Marketplace, then this repository |
| Any other app | Add the server `https://mcp.habitify.me/mcp`, and copy the skill folders if it reads Agent Skills |

## Build the packages

Needs Python 3. Run from the repository root:

```bash
python3 scripts/package.py
```

It writes to `dist/packages/`, checks the file list of every package, and runs `claude plugin validate` on the Claude one if the `claude` command is installed.

| Package | For |
| --- | --- |
| `habitify-claude-<version>.zip` | Claude, upload a plugin file |
| `habitify-openai-<version>.zip` | ChatGPT and Codex, upload a plugin ZIP |
| `habitify-agent-plugin-<version>.zip` | Apps that read [Agent Plugins](https://agent-plugins.org) |
| `habitify-gemini-<version>.zip` | Gemini Apps: unzip, then upload one skill folder at a time. Skills only: add the server yourself |

Claude's plugin directory does not take the ZIP. It reads the `plugins/habitify` folder from GitHub.

The ChatGPT listing has its own name and version. Raise the version in `OPENAI_LISTING` in `scripts/package.py` before each update.
