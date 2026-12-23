import json
import pathlib
import sys
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "app"))
import server  # noqa: E402


class ApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def setUp(self):
        server.API_TOKEN = "test-token"
        server.ENABLE_SIMULATION = False
        server.STATE["healthy"] = True
        server.INCIDENTS.clear()

    def call(self, path, body=None, token=None):
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        req = urllib.request.Request(self.base + path, data=body, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=5) as res:
                return res.status, res.read().decode()
        except urllib.error.HTTPError as err:
            return err.code, err.read().decode()

    def test_health_and_version(self):
        self.assertEqual(self.call("/health")[0], 200)
        self.assertIn("version", json.loads(self.call("/version")[1]))

    def test_simulation_is_off_by_default(self):
        self.assertEqual(self.call("/simulate/failure")[0], 404)
        self.assertEqual(self.call("/health")[0], 200)

    def test_simulation_breaks_and_recovers_health(self):
        server.ENABLE_SIMULATION = True
        self.call("/simulate/failure")
        self.assertEqual(self.call("/health")[0], 503)
        self.call("/simulate/recovery")
        self.assertEqual(self.call("/health")[0], 200)

    def test_write_needs_a_valid_token(self):
        body = b'{"title": "disk full"}'
        self.assertEqual(self.call("/api/incidents", body)[0], 401)
        self.assertEqual(self.call("/api/incidents", body, "wrong")[0], 401)
        self.assertEqual(self.call("/api/incidents", body, "test-token")[0], 201)
        self.assertIn("disk full", self.call("/api/incidents")[1])

    def test_writes_disabled_without_configured_token(self):
        server.API_TOKEN = ""
        self.assertEqual(self.call("/api/incidents", b'{"title": "x"}', "x")[0], 403)

    def test_bad_input_is_rejected(self):
        for body in (b"nope", b"{}", b'{"title": 5}', b'[1]', b'{"title": "  "}'):
            self.assertEqual(self.call("/api/incidents", body, "test-token")[0], 400, body)
        self.assertEqual(self.call("/api/incidents", b"x" * 5000, "test-token")[0], 413)

    def test_metrics_count_status_codes(self):
        self.call("/nope")
        self.assertIn('status="404"', self.call("/metrics")[1])


if __name__ == "__main__":
    unittest.main()
