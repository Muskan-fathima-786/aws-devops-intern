import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lambda_function import lambda_handler

def make_event(method, path, body=None):
    event = {
        "version": "2.0",
        "rawPath": path,
        "requestContext": {"http": {"method": method, "path": path}},
    }
    if body is not None:
        event["body"] = json.dumps(body)
    return event

class LambdaApiTests(unittest.TestCase):
    def test_hello(self):
        result = lambda_handler(make_event("GET", "/hello"), None)
        self.assertEqual(result["statusCode"], 200)
        self.assertIn("Hello", json.loads(result["body"])["message"])

    def test_get_tasks(self):
        result = lambda_handler(make_event("GET", "/tasks"), None)
        self.assertEqual(result["statusCode"], 200)
        self.assertGreaterEqual(json.loads(result["body"])["count"], 1)

    def test_post_task(self):
        result = lambda_handler(make_event("POST", "/tasks", {"title": "Test"}), None)
        self.assertEqual(result["statusCode"], 201)
        self.assertEqual(json.loads(result["body"])["task"]["title"], "Test")

    def test_invalid_post(self):
        result = lambda_handler(make_event("POST", "/tasks", {"title": "  "}), None)
        self.assertEqual(result["statusCode"], 400)

    def test_unknown_route(self):
        result = lambda_handler(make_event("GET", "/missing"), None)
        self.assertEqual(result["statusCode"], 404)

if __name__ == "__main__":
    unittest.main()
