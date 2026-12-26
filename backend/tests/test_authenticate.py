"""Run from backend/: python -m unittest discover tests"""
import os
import unittest
from unittest.mock import patch

from fastapi import FastAPI
from fastapi.testclient import TestClient

from middlewares.authenticate import api_authenticate_key

app = FastAPI()
app.middleware("http")(api_authenticate_key)


@app.get("/api/team/ping")
def ping():
    return "ok"


class AuthenticateTests(unittest.TestCase):
    def status(self, path="/api/team/ping", key=None, configured="secret"):
        headers = {} if key is None else {"X-API-KEY": key}
        with patch.dict(os.environ, {"AUTHENTICATED_KEY": configured}):
            return TestClient(app).get(path, headers=headers).status_code

    def test_correct_key_is_allowed(self):
        self.assertEqual(self.status(key="secret"), 200)

    def test_missing_or_wrong_key_is_rejected(self):
        for key in (None, "", "wrong"):
            self.assertEqual(self.status(key=key), 403)

    def test_unconfigured_backend_fails_closed(self):
        self.assertEqual(self.status(key="", configured=""), 503)

    def test_docs_stay_public(self):
        self.assertEqual(self.status("/docs"), 200)


if __name__ == "__main__":
    unittest.main()
