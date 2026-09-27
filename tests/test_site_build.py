"""Unit tests for hummbl-learning-mechanics static edge SPA builder and artifacts."""

import json
import unittest
from pathlib import Path


class TestSiteBuild(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parent.parent
        self.public_dir = self.root / "public"

    def test_public_html_exists_and_valid(self):
        index_file = self.public_dir / "index.html"
        self.assertTrue(index_file.exists(), "index.html must exist")
        content = index_file.read_text(encoding="utf-8")
        self.assertIn("<!DOCTYPE html>", content)
        self.assertIn("HUMMBL Learning Mechanics", content)
        self.assertIn('id="app"', content)
        self.assertIn('id="lanes-container"', content)
        self.assertIn('id="questions-container"', content)
        self.assertNotIn("https://cdn.jsdelivr.net", content)
        self.assertNotIn("https://unpkg.com", content)

    def test_api_endpoints_valid_json(self):
        data_json = self.public_dir / "api" / "data.json"
        questions_json = self.public_dir / "api" / "questions.json"
        lanes_json = self.public_dir / "api" / "lanes.json"

        self.assertTrue(data_json.exists(), "data.json must exist")
        self.assertTrue(questions_json.exists(), "questions.json must exist")
        self.assertTrue(lanes_json.exists(), "lanes.json must exist")

        with open(data_json, "r", encoding="utf-8") as f:
            data = json.load(f)
            self.assertEqual(data.get("name"), "hummbl-learning-mechanics")
            self.assertIn("lanes", data)
            self.assertIn("questions", data)

        with open(questions_json, "r", encoding="utf-8") as f:
            questions = json.load(f)
            self.assertIsInstance(questions, list)
            self.assertEqual(len(questions), 10)

        with open(lanes_json, "r", encoding="utf-8") as f:
            lanes = json.load(f)
            self.assertIsInstance(lanes, list)
            self.assertEqual(len(lanes), 6)

    def test_security_headers_and_manifest(self):
        headers_file = self.public_dir / "_headers"
        manifest_file = self.public_dir / "manifest.json"

        self.assertTrue(headers_file.exists(), "_headers must exist")
        self.assertTrue(manifest_file.exists(), "manifest.json must exist")

        headers_content = headers_file.read_text(encoding="utf-8")
        self.assertIn("Content-Security-Policy", headers_content)
        self.assertIn("X-Frame-Options: DENY", headers_content)


if __name__ == "__main__":
    unittest.main()
