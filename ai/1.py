import json
import os
import shutil
import subprocess
import time
import urllib.request
from pathlib import Path


def load_env_file(path: Path) -> None:
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def find_ollama_executable() -> str | None:
    candidates = []
    cli_path = shutil.which("ollama")
    if cli_path:
        candidates.append(cli_path)

    home_dir = os.path.expanduser("~")
    candidates.extend([
        os.path.join(home_dir, "AppData", "Local", "Programs", "Ollama", "ollama.exe"),
        os.path.join("C:\\", "Program Files", "Ollama", "ollama.exe"),
        os.path.join("C:\\", "Program Files (x86)", "Ollama", "ollama.exe"),
    ])

    for candidate in candidates:
        if candidate and os.path.exists(candidate):
            return candidate
    return None


def get_ollama_models() -> list[str] | None:
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
        models = payload.get("models")
        if not isinstance(models, list):
            return None
        return [model["name"] for model in models if isinstance(model, dict) and isinstance(model.get("name"), str)]
    except Exception:
        return None


def is_ollama_available() -> bool:
    return get_ollama_models() is not None


def ensure_ollama_server() -> bool:
    if is_ollama_available():
        return True

    ollama_path = find_ollama_executable()
    if not ollama_path:
        return False

    try:
        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        subprocess.Popen(
            [ollama_path, "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creation_flags,
            start_new_session=True,
        )
    except Exception:
        return False

    for _ in range(20):
        if is_ollama_available():
            return True
        time.sleep(0.5)
    return False


def try_ollama_story(prompt: str, model_name: str = "llama3.2") -> str | None:
    try:
        request_body = json.dumps({
            "model": model_name,
            "prompt": prompt,
            "stream": False,
        }).encode("utf-8")
        request = urllib.request.Request(
            "http://localhost:11434/api/generate",
            data=request_body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=600) as response:
            payload = json.loads(response.read().decode("utf-8"))
        output = payload.get("response", "").strip()
        return output or None
    except Exception as exc:
        print(f"Local Ollama generation failed: {exc}")
        return None


load_env_file(Path(__file__).with_name(".env"))

character = input("Character: ")
place = input("Location: ")
theme = input("Theme: ")

prompt = f"""Write a short story.
Character: {character}
Location: {place}
Theme: {theme}
Use simple language."""

model_name = os.getenv("OLLAMA_MODEL", "llama3.2")
if not ensure_ollama_server():
    raise SystemExit(
        "Ollama server is unavailable. Start Ollama and confirm "
        "http://localhost:11434/api/tags responds."
    )

installed_models = get_ollama_models() or []
if model_name not in installed_models and f"{model_name}:latest" not in installed_models:
    ollama_path = find_ollama_executable()
    pull_command = f'"{ollama_path}" pull {model_name}' if ollama_path else f"ollama pull {model_name}"
    raise SystemExit(
        f"Ollama is running, but model '{model_name}' is not installed. "
        f"Download it with: {pull_command}"
    )

story = try_ollama_story(prompt, model_name)
if not story:
    raise SystemExit(f"Ollama model '{model_name}' did not return a story.")

print(f"Using local Ollama model: {model_name}\n")
print(story)
