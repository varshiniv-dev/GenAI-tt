"""Flask application for the local StoryForge AI story generator."""

import logging
import os
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from ollama_service import (
    ensure_ollama_server,
    find_ollama_executable,
    get_ollama_models,
    load_env_file,
    try_ollama_story,
)


load_env_file(Path(__file__).with_name(".env"))

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False
logger = logging.getLogger(__name__)


@app.get("/")
def index():
    """Render the StoryForge homepage."""
    return render_template("index.html")


@app.get("/api/status")
def api_status():
    """Report the local Ollama installation, server, and model status."""
    ollama_installed = find_ollama_executable() is not None
    server_running = ensure_ollama_server()
    models = get_ollama_models() if server_running else None
    connected = server_running and models is not None
    error = None

    if not ollama_installed and not server_running:
        error = "Ollama was not found. Install Ollama to generate stories locally."
    elif not server_running:
        error = "Ollama is installed, but its server could not be reached or started."
    elif models is None:
        error = "Ollama is running, but its model list could not be retrieved."
    elif not models:
        error = "Ollama is running, but no models are installed. Run: ollama pull llama3.2"

    return jsonify(
        {
            "available": connected,
            "ollama_installed": ollama_installed,
            "server_running": server_running,
            "models": models or [],
            "model_count": len(models or []),
            "default_model": os.getenv("OLLAMA_MODEL", "llama3.2"),
            "error": error,
        }
    )


@app.post("/generate")
def generate():
    """Generate a story from validated JSON inputs using the local Ollama API."""
    if not request.is_json:
        return jsonify({"error": "Send the story details as JSON."}), 400

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "The request body must be a valid JSON object."}), 400

    fields = ("character", "location", "theme")
    values = {}
    for field in fields:
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            return jsonify({"error": f"Please enter a {field}."}), 400
        value = value.strip()
        if len(value) > 160:
            return jsonify({"error": f"{field.title()} must be 160 characters or fewer."}), 400
        values[field] = value

    model = data.get("model", os.getenv("OLLAMA_MODEL", "llama3.2"))
    if not isinstance(model, str) or not model.strip():
        return jsonify({"error": "Choose an installed Ollama model."}), 400
    model = model.strip()

    if not ensure_ollama_server():
        if find_ollama_executable() is None:
            message = "Ollama was not found. Install it to generate stories locally."
        else:
            message = "Could not connect to Ollama. Start Ollama and try again."
        return jsonify({"error": message}), 503

    models = get_ollama_models()
    if models is None:
        return jsonify({"error": "Could not retrieve the installed Ollama models."}), 503
    if model not in models:
        return jsonify(
            {
                "error": (
                    f"Model '{model}' is not installed. Choose an installed model "
                    "or download one with: ollama pull llama3.2"
                )
            }
        ), 400

    prompt = (
        "Write an original, engaging short story of about 300 words in clear, vivid language. "
        "Keep it to no more than five paragraphs. "
        "Give it a concise title on the first line in exactly this format: "
        "Title: Your Title. Then write the story in several readable paragraphs. "
        "Do not add notes before or after the story.\n\n"
        f"Main character: {values['character']}\n"
        f"Location: {values['location']}\n"
        f"Theme or genre: {values['theme']}\n"
    )
    story = try_ollama_story(prompt, model)
    if not story:
        return jsonify(
            {
                "error": (
                    "Ollama did not return a story. Check that the selected model "
                    "is available, then try again."
                )
            }
        ), 502

    title = "Your Story"
    story_text = story.strip()
    first_line, separator, remainder = story_text.partition("\n")
    if first_line.strip().lower().startswith("title:"):
        title = first_line.split(":", 1)[1].strip() or title
        if separator:
            story_text = remainder.strip()
    elif separator and len(first_line.strip()) <= 100:
        candidate_title = first_line.strip().strip("#*").strip()
        if candidate_title and not candidate_title.endswith((".", "!", "?", ":", ";")):
            title = candidate_title
            story_text = remainder.strip()

    if not story_text:
        return jsonify({"error": "Ollama returned an empty story. Please try again."}), 502

    return jsonify({"title": title, "story": story_text, "model": model})


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app.run(host="127.0.0.1", port=5000, debug=False)
