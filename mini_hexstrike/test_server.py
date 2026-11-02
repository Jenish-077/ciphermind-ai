"""Smoke tests for the allowlisted worker (no network scans)."""
import unittest

import mini_hexstrike.server as mini


class MiniHexStrikeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = mini.app.test_client()

    def test_health(self) -> None:
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertEqual(body["status"], "healthy")
        self.assertIn("hello", body["tools"])

    def test_run_hello(self) -> None:
        response = self.client.post("/run", json={"tool": "hello"})
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertTrue(body["success"])
        self.assertEqual(body["tool"], "hello")
        self.assertIn("mini-hexstrike-ok", body["stdout"])

    def test_reject_unknown_tool(self) -> None:
        response = self.client.post("/run", json={"tool": "nmap"})
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.get_json()["success"])

    def test_reject_extra_args(self) -> None:
        response = self.client.post("/run", json={"tool": "hello", "args": ["-n", "hack"]})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
