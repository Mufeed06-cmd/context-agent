# Context Agent

A lightweight CLI that gives your local Ollama AI **persistent memory** using 4 plain text files.

> ⚠️ This is a **separate project** from [AutoAgent AI](https://github.com/Mufeed06-cmd/autoagent-ai)

## How It Works

Every time you chat, the agent reads 4 files and prepends them as context to every Ollama prompt:

| File | Purpose |
|------|---------|
| `agent.md` | Who you are — name, stack, preferences |
| `memory.md` | Things the AI has learned about you |
| `skills.md` | Reusable task templates (lab records, resume bullets, etc.) |
| `tasks.md` | Your current to-do list |

## Setup

```bash
# 1. Clone this repo
git clone https://github.com/Mufeed06-cmd/context-agent
cd context-agent

# 2. Install dependency
pip install requests

# 3. Make sure Ollama is running
ollama serve
ollama pull qwen2.5-coder:7b

# 4. Run
python agent.py
```

## Commands

| Command | What it does |
|---------|-------------|
| `/remember <text>` | Saves text to `memory.md` permanently |
| `/skill <name>` | Runs a skill from `skills.md` |
| `/tasks` | Shows your task list |
| `/quit` | Exit |

## Adding a New Skill

Open `skills.md` and add:

```markdown
## my-skill-name
Instructions for what the AI should do...
```

Then invoke with `/skill my-skill-name`

## Customizing

- Edit `agent.md` with your actual info
- Edit `memory.md` to pre-load things you want the AI to always know
- Change `MODEL` in `agent.py` to use a different Ollama model

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com) running locally
- `requests` library (`pip install requests`)
