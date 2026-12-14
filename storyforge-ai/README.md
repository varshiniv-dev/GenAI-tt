# StoryForge AI

StoryForge AI is a local-first short-story generator built with Flask and Ollama. It uses the Ollama server on your computer; prompts and generated stories are not sent to an external AI service.

## What it does

- Creates original stories from a character, location, and theme.
- Finds the installed Ollama command and starts `ollama serve` when the API is not already responding.
- Reads installed model names from Ollama's `/api/tags` endpoint and lets you select one.
- Sends generation requests to Ollama's `/api/generate` endpoint.
- Shows server/model status and useful connection or generation errors.
- Supports copying and downloading stories as `.txt`.

## Requirements

- Windows 10 or 11.
- Python 3.10 or later.
- Ollama for Windows.
- At least one Ollama model downloaded (the default is `llama3.2`).

## Install Python dependencies

Open PowerShell in this `storyforge-ai` folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell prevents environment activation, either allow it for the current terminal with `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, or run the virtual environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Install and prepare Ollama

1. Download and install Ollama for Windows from [ollama.com/download](https://ollama.com/download).
2. Open a new PowerShell window after installation so the `ollama` command is available.
3. Download the default model:

   ```powershell
   ollama pull llama3.2
   ```

4. Confirm Ollama responds and the model is listed:

   ```powershell
   ollama list
   ```

Ollama's Windows app normally keeps its local server available. If it is not running, StoryForge will try to start it using the discovered Ollama executable. You can also start it manually in a separate terminal:

```powershell
ollama serve
```

The app expects Ollama's local API at `http://127.0.0.1:11434` by default.

## Run the website

From the `storyforge-ai` folder, activate the virtual environment if needed and run:

```powershell
python app.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000). To stop the Flask server, press `Ctrl+C` in the terminal.

Alternatively, on Windows without activating the environment:

```powershell
.\.venv\Scripts\python.exe app.py
```

## Configuration

The included `.env` file contains non-secret local defaults:

```dotenv
OLLAMA_HOST=http://127.0.0.1:11434
OLLAMA_MODEL=llama3.2
```

Change `OLLAMA_MODEL` to an installed model to choose the initial selection. The model dropdown is populated from the running Ollama server, so any installed model can be selected. To use Ollama on a different local address, change `OLLAMA_HOST` to its base URL. Do not expose Ollama's unauthenticated API to untrusted networks.

Install additional models from PowerShell, for example:

```powershell
ollama pull mistral
```

## Test

The automated tests use Flask's test client and mock the Ollama HTTP API. They validate routes, input errors, model listing, story generation, and Ollama failure handling without requiring a running model:

```powershell
python -m unittest discover -s tests -v
```

To confirm your actual local Ollama instance and models, run `ollama list`, start the website, and check the status indicator on the page. A real story generation requires Ollama to be installed, running, and to have the selected model downloaded.

## Project layout

```text
storyforge-ai/
├── app.py
├── ollama_service.py
├── .env
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── tests/
    └── test_app.py
```
