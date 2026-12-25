import io
import sys
import unittest
from pathlib import Path
from email.message import Message

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.server import _read_json_body, _same_origin, MAX_PROTOCOL_BODY


class FakeHandler:
    def __init__(self, origin, host="127.0.0.1:8080"):
        self.headers = Message()
        self.headers["Origin"] = origin
        self.headers["Host"] = host


class ServerBoundaryTests(unittest.TestCase):
    def test_accepts_matching_loopback_origin(self):
        self.assertTrue(_same_origin(FakeHandler("http://127.0.0.1:8080")))

    def test_rejects_foreign_origin(self):
        self.assertFalse(_same_origin(FakeHandler("https://attacker.example")))

    def test_rejects_missing_origin(self):
        handler = FakeHandler("http://127.0.0.1:8080")
        del handler.headers["Origin"]
        self.assertFalse(_same_origin(handler))

    def test_rejects_non_loopback_host_even_when_origin_matches(self):
        self.assertFalse(_same_origin(FakeHandler("http://router.example:8080", "router.example:8080")))

    def test_reads_bounded_json_object(self):
        headers = Message()
        headers["Content-Type"] = "application/json"
        headers["Content-Length"] = "7"
        self.assertEqual(_read_json_body(headers, io.BytesIO(b'{"a":1}'), 100), {"a": 1})

    def test_rejects_wrong_content_type(self):
        headers = Message()
        headers["Content-Type"] = "text/plain"
        headers["Content-Length"] = "2"
        with self.assertRaises(TypeError):
            _read_json_body(headers, io.BytesIO(b"{}"), 100)

    def test_rejects_transfer_encoding(self):
        headers = Message()
        headers["Content-Type"] = "application/json"
        headers["Content-Length"] = "2"
        headers["Transfer-Encoding"] = "chunked"
        with self.assertRaises(ValueError):
            _read_json_body(headers, io.BytesIO(b"{}"), 100)

    def test_rejects_oversized_body(self):
        headers = Message()
        headers["Content-Type"] = "application/json"
        headers["Content-Length"] = str(MAX_PROTOCOL_BODY + 1)
        with self.assertRaises(OverflowError):
            _read_json_body(headers, io.BytesIO(b""), MAX_PROTOCOL_BODY)

    def test_rejects_non_object_json(self):
        headers = Message()
        headers["Content-Type"] = "application/json"
        headers["Content-Length"] = "2"
        with self.assertRaises(ValueError):
            _read_json_body(headers, io.BytesIO(b"[]"), 100)


if __name__ == "__main__":
    unittest.main()
