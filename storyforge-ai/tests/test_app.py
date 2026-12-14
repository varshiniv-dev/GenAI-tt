import json
import unittest
from unittest.mock import patch

import app as storyforge_app
import ollama_service


class StoryForgeRouteTests(unittest.TestCase):
    def setUp(self):
        storyforge_app.app.config.update(TESTING=True)
        self.client = storyforge_app.app.test_client()

    def test_homepage_renders(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Every great story", response.data)

    def test_frontend_assets_are_served(self):
        css = self.client.get("/static/css/style.css")
        javascript = self.client.get("/static/js/script.js")

        self.assertEqual(css.status_code, 200)
        self.assertIn(b".workspace-grid", css.data)
        self.assertEqual(javascript.status_code, 200)
        self.assertIn(b"loadStatus", javascript.data)
        css.close()
        javascript.close()

    @patch("app.find_ollama_executable", return_value="ollama.exe")
    @patch("app.ensure_ollama_server", return_value=True)
    @patch("app.get_ollama_models", return_value=["llama3.2:latest", "mistral:latest"])
    def test_status_reports_installed_models(self, _models, _server, _executable):
        response = self.client.get("/api/status")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["models"],
            ["llama3.2:latest", "mistral:latest"],
        )
        self.assertEqual(response.get_json()["model_count"], 2)
        self.assertTrue(response.get_json()["available"])

    def test_status_reports_missing_ollama(self):
        with (
            patch("app.find_ollama_executable", return_value=None),
            patch("app.ensure_ollama_server", return_value=False),
        ):
            response = self.client.get("/api/status")

        self.assertFalse(response.get_json()["available"])
        self.assertIn("not found", response.get_json()["error"])

    def test_generate_rejects_missing_inputs(self):
        response = self.client.post("/generate", json={"character": "Mira"})

        self.assertEqual(response.status_code, 400)
        self.assertIn("location", response.get_json()["error"])

    def test_generate_rejects_non_json(self):
        response = self.client.post("/generate", data="character=Mira")

        self.assertEqual(response.status_code, 400)
        self.assertIn("JSON", response.get_json()["error"])

    def test_generate_rejects_uninstalled_model(self):
        with (
            patch("app.ensure_ollama_server", return_value=True),
            patch("app.get_ollama_models", return_value=["llama3.2:latest"]),
        ):
            response = self.client.post(
                "/generate",
                json={
                    "character": "Mira",
                    "location": "The old harbor",
                    "theme": "Mystery",
                    "model": "missing-model",
                },
            )

        self.assertEqual(response.status_code, 400)
        self.assertIn("not installed", response.get_json()["error"])

    def test_generate_returns_story_and_extracts_title(self):
        with (
            patch("app.ensure_ollama_server", return_value=True),
            patch("app.get_ollama_models", return_value=["llama3.2"]),
            patch(
                "app.try_ollama_story",
                return_value="Title: The Lantern Keeper\n\nMira found a light.",
            ) as generate,
        ):
            response = self.client.post(
                "/generate",
                json={
                    "character": "Mira",
                    "location": "The old harbor",
                    "theme": "Mystery",
                    "model": "llama3.2",
                },
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            {
                "title": "The Lantern Keeper",
                "story": "Mira found a light.",
                "model": "llama3.2",
            },
        )
        self.assertIn("Mira", generate.call_args.args[0])

    def test_generate_uses_unlabelled_first_line_as_title(self):
        with (
            patch("app.ensure_ollama_server", return_value=True),
            patch("app.get_ollama_models", return_value=["llama3.2"]),
            patch(
                "app.try_ollama_story",
                return_value="The Lighthouse Keeper's Secret\n\nMira found a light.",
            ),
        ):
            response = self.client.post(
                "/generate",
                json={
                    "character": "Mira",
                    "location": "The old harbor",
                    "theme": "Mystery",
                    "model": "llama3.2",
                },
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["title"], "The Lighthouse Keeper's Secret")
        self.assertEqual(response.get_json()["story"], "Mira found a light.")

    def test_generate_reports_unavailable_server(self):
        with (
            patch("app.ensure_ollama_server", return_value=False),
            patch("app.find_ollama_executable", return_value="ollama.exe"),
        ):
            response = self.client.post(
                "/generate",
                json={
                    "character": "Mira",
                    "location": "The old harbor",
                    "theme": "Mystery",
                    "model": "llama3.2",
                },
            )

        self.assertEqual(response.status_code, 503)
        self.assertIn("connect to Ollama", response.get_json()["error"])

    def test_generate_reports_backend_failure(self):
        with (
            patch("app.ensure_ollama_server", return_value=True),
            patch("app.get_ollama_models", return_value=["llama3.2"]),
            patch("app.try_ollama_story", return_value=None),
        ):
            response = self.client.post(
                "/generate",
                json={
                    "character": "Mira",
                    "location": "The old harbor",
                    "theme": "Mystery",
                    "model": "llama3.2",
                },
            )

        self.assertEqual(response.status_code, 502)
        self.assertIn("did not return a story", response.get_json()["error"])


class OllamaServiceTests(unittest.TestCase):
    def test_get_models_reads_ollama_tags_response(self):
        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return None

            def read(self):
                return json.dumps(
                    {"models": [{"name": "llama3.2:latest"}, {"other": "ignored"}]}
                ).encode("utf-8")

        with patch.object(ollama_service.urllib.request, "urlopen", return_value=FakeResponse()):
            models = ollama_service.get_ollama_models()

        self.assertEqual(models, ["llama3.2:latest"])

    def test_get_models_rejects_non_object_response(self):
        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return None

            def read(self):
                return b"[]"

        with patch.object(ollama_service.urllib.request, "urlopen", return_value=FakeResponse()):
            models = ollama_service.get_ollama_models()

        self.assertIsNone(models)

    def test_story_request_uses_local_generate_endpoint_and_model(self):
        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return None

            def read(self):
                return b'{"response":"A story."}'

        with patch.object(ollama_service.urllib.request, "urlopen", return_value=FakeResponse()) as urlopen:
            story = ollama_service.try_ollama_story("Write a story.", "llama3.2")

        self.assertEqual(story, "A story.")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "http://127.0.0.1:11434/api/generate")
        self.assertEqual(json.loads(request.data)["model"], "llama3.2")
        self.assertEqual(json.loads(request.data)["options"]["num_predict"], 550)

    def test_availability_uses_lightweight_version_endpoint(self):
        class FakeResponse:
            status = 200

            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return None

        with patch.object(ollama_service.urllib.request, "urlopen", return_value=FakeResponse()) as urlopen:
            self.assertTrue(ollama_service.is_ollama_available())

        self.assertEqual(urlopen.call_args.args[0], "http://127.0.0.1:11434/api/version")


if __name__ == "__main__":
    unittest.main()
