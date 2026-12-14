"""Small, dependency-free helpers for communicating with local Ollama."""

import json
import logging
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path


logger = logging.getLogger(__name__)
DEFAULT_OLLAMA_HOST = "http://127.0.0.1:11434"


def _ollama_url(endpoint: str) -> str:
    """Build an Ollama API URL without exposing host configuration to clients."""
    host = os.getenv("OLLAMA_HOST", DEFAULT_OLLAMA_HOST).rstrip("/")
    return f"{host}/{endpoint.lstrip('/')}"


def load_env_file(path: Path) -> None:
    """Load simple KEY=VALUE settings without overriding existing environment values."""
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


def find_ollama_executable() -> str | None:
    """Find the Ollama CLI on PATH or in common Windows installation folders."""
    candidates = []
    cli_path = shutil.which("ollama")
    if cli_path:
        candidates.append(cli_path)

    home_dir = os.path.expanduser("~")
    candidates.extend(
        [
            os.path.join(home_dir, "AppData", "Local", "Programs", "Ollama", "ollama.exe"),
            os.path.join("C:\\", "Program Files", "Ollama", "ollama.exe"),
            os.path.join("C:\\", "Program Files (x86)", "Ollama", "ollama.exe"),
        ]
    )

    for candidate in candidates:
        if candidate and os.path.isfile(candidate):
            return candidate
    return None


def get_ollama_models() -> list[str] | None:
    """Return installed model names, or None when the local API is unavailable."""
    try:
        with urllib.request.urlopen(_ollama_url("/api/tags"), timeout=3) as response:
            payload = json.loads(response.read().decode("utf-8"))
        if not isinstance(payload, dict):
            logger.warning("Ollama returned an invalid model list.")
            return None
        models = payload.get("models")
        if not isinstance(models, list):
            logger.warning("Ollama returned an invalid model list.")
            return None
        return [
            model["name"]
            for model in models
            if isinstance(model, dict) and isinstance(model.get("name"), str)
        ]
    except (OSError, ValueError, urllib.error.URLError, TimeoutError) as exc:
        logger.info("Could not retrieve Ollama models: %s", exc)
        return None


def is_ollama_available() -> bool:
    """Check the lightweight version endpoint without requesting model metadata."""
    try:
        with urllib.request.urlopen(_ollama_url("/api/version"), timeout=2) as response:
            return response.status == 200
    except (OSError, urllib.error.URLError, TimeoutError) as exc:
        logger.info("Ollama server is not responding: %s", exc)
        return False


def ensure_ollama_server() -> bool:
    """Use an existing Ollama server or start the local CLI server if possible."""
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
    except OSError as exc:
        logger.warning("Could not start the Ollama server: %s", exc)
        return False

    for _ in range(20):
        if is_ollama_available():
            return True
        time.sleep(0.5)
    return False


def try_ollama_story(prompt: str, model_name: str = "llama3.2") -> str | None:
    """Generate one non-streaming response from the selected local model."""
    request_body = json.dumps(
        {
            "model": model_name,
            "prompt": prompt,
            "stream": False,
            "options": {"num_predict": 550},
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        _ollama_url("/api/generate"),
        data=request_body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=600) as response:
            payload = json.loads(response.read().decode("utf-8"))
        if not isinstance(payload, dict):
            logger.warning("Ollama returned an invalid story response.")
            return None
        output = payload.get("response")
        if not isinstance(output, str) or not output.strip():
            logger.warning("Ollama returned an empty or invalid story response.")
            return None
        return output.strip()
    except (OSError, ValueError, urllib.error.URLError, TimeoutError) as exc:
        logger.warning("Local Ollama generation failed: %s", exc)
        return None
