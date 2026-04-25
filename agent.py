import requests
import os
from datetime import datetime

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5-coder:7b"
FILES = ["agent.md", "memory.md", "skills.md", "tasks.md"]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def read_file(filename):
    path = os.path.join(BASE_DIR, filename)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return ""


def write_to_memory(text):
    path = os.path.join(BASE_DIR, "memory.md")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"\n- {text}")
    print(f"[memory saved]")


def get_skill(name):
    skills_content = read_file("skills.md")
    # Find the skill block by heading
    lines = skills_content.split("\n")
    capturing = False
    skill_lines = []
    for line in lines:
        if line.strip() == f"## {name}":
            capturing = True
            continue
        if capturing:
            if line.startswith("## "):
                break
            skill_lines.append(line)
    if skill_lines:
        return "\n".join(skill_lines).strip()
    return None


def build_system_prompt():
    parts = []
    for f in FILES:
        content = read_file(f)
        if content:
            parts.append(f"=== {f} ===\n{content}")
    return "\n\n".join(parts)


def ask_ollama(system_prompt, user_prompt):
    full_prompt = f"{system_prompt}\n\n=== User Request ===\n{user_prompt}"
    payload = {
        "model": MODEL,
        "prompt": full_prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        return response.json().get("response", "[no response]")
    except requests.exceptions.ConnectionError:
        return "[error] Ollama is not running. Start it with: ollama serve"
    except Exception as e:
        return f"[error] {str(e)}"


def main():
    print("=" * 50)
    print("  Context Agent — Ollama with Persistent Memory")
    print("=" * 50)
    print("Commands:")
    print("  /remember <text>   — save something to memory")
    print("  /skill <name>      — invoke a skill from skills.md")
    print("  /tasks             — show current tasks")
    print("  /quit              — exit")
    print("=" * 50)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n[exiting]")
            break

        if not user_input:
            continue

        # /quit
        if user_input.lower() in ["/quit", "/exit", "quit", "exit"]:
            print("[exiting]")
            break

        # /remember
        if user_input.startswith("/remember "):
            text = user_input[len("/remember "):].strip()
            if text:
                write_to_memory(text)
            else:
                print("[usage] /remember <what to remember>")
            continue

        # /tasks
        if user_input == "/tasks":
            print(read_file("tasks.md"))
            continue

        # /skill
        if user_input.startswith("/skill "):
            skill_name = user_input[len("/skill "):].strip()
            skill_prompt = get_skill(skill_name)
            if not skill_prompt:
                print(f"[error] Skill '{skill_name}' not found in skills.md")
                continue
            # Ask what content to apply the skill to
            content = input(f"[skill: {skill_name}] Paste your content:\n> ").strip()
            user_input = f"{skill_prompt}\n\nContent:\n{content}"

        # Build context + send to Ollama
        system_prompt = build_system_prompt()
        print("\nAgent: ", end="", flush=True)
        response = ask_ollama(system_prompt, user_input)
        print(response)


if __name__ == "__main__":
    main()
