"""Exercise the fictional API's real local HTTP responses, not just fixtures."""
import json
from pathlib import Path
import sys
from threading import Thread
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "api"))
from mock_server import create_server

CONTRACT = json.loads((ROOT / "api/openapi.json").read_text(encoding="utf-8"))
RESPONSES = CONTRACT["paths"]["/v1/users/{user_id}/permissions"]["get"]["responses"]


class PermissionsContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server(0)
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def request(self, user, token):
        headers = {"Accept": "application/json"}
        if token is not None:
            headers["Authorization"] = f"Bearer {token}"
        req = Request(f"{self.base_url}/v1/users/{user}/permissions", headers=headers)
        try:
            response = urlopen(req, timeout=3)
        except HTTPError as error:
            response = error
        with response:
            return response.status, response.headers, json.load(response)

    def check(self, user, token, expected_status):
        status, headers, body = self.request(user, token)
        self.assertEqual(status, expected_status)
        self.assertEqual(headers.get_content_type(), "application/json")
        self.assertEqual(body, RESPONSES[str(status)]["content"]["application/json"]["example"])
        return headers, body

    def test_success(self):
        _, body = self.check("usr_1042", "demo-admin", 200)
        self.assertEqual(body["user_id"], "usr_1042")
        self.assertEqual(len(body["permissions"]), 6)
        self.assertEqual(len({p["module"] for p in body["permissions"]}), 6)

    def test_bad_user_id(self):
        self.check("invalid", "demo-admin", 400)

    def test_missing_token(self):
        self.check("usr_1042", None, 401)

    def test_invalid_token(self):
        self.check("usr_1042", "not-a-demo-token", 401)

    def test_forbidden(self):
        self.check("usr_1042", "demo-support", 403)

    def test_unknown_user(self):
        self.check("usr_9999", "demo-admin", 404)

    def test_rate_limit_example(self):
        headers, _ = self.check("usr_1042", "demo-throttled", 429)
        self.assertEqual(headers["Retry-After"], "60")

    def test_forbidden_does_not_disclose_user_exists(self):
        self.check("usr_9999", "demo-support", 403)


if __name__ == "__main__":
    unittest.main(verbosity=2)
