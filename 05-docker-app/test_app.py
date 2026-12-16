"""Automated tests for the app. Run with:  python -m unittest -v
(put this file in 05-docker-app, next to app.py)"""
import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import HTTPServer

from app import Handler


class AppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Start the app on a random free port, inside this test process
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        url = f"http://127.0.0.1:{self.port}{path}"
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_home_returns_message(self):
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn("message", body)

    def test_health_is_ok(self):
        status, body = self.get("/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, {"status": "ok"})

    def test_unknown_page_is_404(self):
        status, _ = self.get("/does-not-exist")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
