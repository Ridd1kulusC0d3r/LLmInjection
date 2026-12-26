"""Assertions for examples/model_file_magic_guard.py (extension vs content, and check-then-use hash)."""

import json
import pickle
import struct
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import model_file_magic_guard as m  # noqa: E402


def safetensors_bytes() -> bytes:
    header = json.dumps({"w": {"dtype": "F32", "shape": [1], "data_offsets": [0, 4]}}).encode()
    return struct.pack("<Q", len(header)) + header + b"\0\0\0\0"


class ModelFileMagicGuardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name: str, data: bytes) -> str:
        path = self.dir / name
        path.write_bytes(data)
        return str(path)

    def test_real_safetensors_passes(self):
        result = m.check(self.write("ok.safetensors", safetensors_bytes()))
        self.assertTrue(result["ok"])
        self.assertEqual(result["kind"], "safetensors")

    def test_pickle_renamed_to_safetensors_is_flagged(self):
        # benign pickle: only the byte layout matters here
        result = m.check(self.write("swap.safetensors", pickle.dumps({"benign": 1}, protocol=4)))
        self.assertFalse(result["ok"])
        self.assertEqual(result["kind"], "pickle")
        self.assertTrue(any(".safetensors" in p for p in result["problems"]))

    def test_zip_checkpoint_is_recognised(self):
        self.assertEqual(m.sniff(b"PK\x03\x04" + b"\0" * 20), "zip")

    def test_hash_mismatch_is_flagged(self):
        path = self.write("ok.safetensors", safetensors_bytes())
        self.assertFalse(m.check(path, "00" * 32)["ok"])
        good = m.check(path)["sha256"]
        self.assertTrue(m.check(path, good.upper())["ok"])

    def test_unknown_bytes(self):
        self.assertEqual(m.sniff(b"hello world, not a model"), "unknown")


if __name__ == "__main__":
    unittest.main()
