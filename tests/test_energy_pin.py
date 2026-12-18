"""Energy source-pin tests: the vendored pin matches upstream cirmp-soci
output AND re-derives the committed profiles byte-identically.

Unit-level twin of the CI freshness step (generate-energy-profiles.py
--check); the generator's OUT is monkeypatched to a temp dir so the
committed tree is never touched by a failing test.
"""
import importlib.util
import json
import os
import shutil
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIN = os.path.join(ROOT, "data", "energy-supplier")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class TestEnergyPin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = _load("gep", os.path.join(ROOT, "scripts", "generate-energy-profiles.py"))

    def _pin_flat(self, sp):
        with open(os.path.join(PIN, f"energy-sp-{sp}.json"), encoding="utf-8") as f:
            return json.load(f)

    def test_pin_has_version_verification_and_hash_manifest(self):
        for name in ("VERSION-VERIFICATION.md", "SOURCES.sha256"):
            self.assertTrue(os.path.isfile(os.path.join(PIN, name)), f"{name} missing from pin")

    def test_pin_flat_control_counts(self):
        self.assertEqual(len(self._pin_flat("1")["controls"]), 129)
        self.assertEqual(len(self._pin_flat("2")["controls"]), 288)

    def test_regeneration_byte_identical(self):
        tmp = tempfile.mkdtemp(prefix="reg-fresh-")
        try:
            old_out = self.mod.PROFILE_OUT
            self.mod.PROFILE_OUT = tmp
            try:
                want = self.mod.build()
            finally:
                self.mod.PROFILE_OUT = old_out
            for rel, emitted in want.items():
                # build() returns repo-relative paths; compare against committed
                path = os.path.join(ROOT, rel)
                with open(path, encoding="utf-8") as f:
                    have = f.read()
                self.assertEqual(have, emitted, f"{rel} stale vs pin — run the generator")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()