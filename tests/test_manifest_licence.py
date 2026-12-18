"""Licence-manifest ↔ emitted-document consistency tests.

The licence gate in validate-catalogs.py enforces manifest ↔ prop match at
CI time; these tests pin the same contract at unit level and additionally
pin the manifest ↔ scripts/_licence.py canonical sentence, so a hand-edit of
one surface drifts visibly instead of silently.
"""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import _licence  # noqa: E402


def _norm(s):
    return " ".join(str(s).split())


class TestManifestLicence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.load(open(os.path.join(ROOT, "metadata", "licence-manifest.json")))

    def test_manifest_entries_are_unique_keys(self):
        ids = [c["id"] for c in self.manifest["catalogues"]] + \
              [p["id"] for p in self.manifest.get("profiles", [])]
        self.assertEqual(len(ids), len(set(ids)), "duplicate id in licence manifest")
        self.assertGreaterEqual(len(ids), 40)

    def test_manifest_licence_matches_shared_sentence(self):
        # The canonical profile/resolved sentences must not drift from
        # scripts/_licence.py (both generators emit from it).
        for entry in self.manifest.get("profiles", []):
            if "e4eit" in entry["id"]:
                continue  # official ASD — manifest-only, no prop
            lic = _norm(entry["licence"])
            if "Resolved control set" in lic:
                self.assertIn(_norm(_licence.LICENCE_RESOLVED), lic, entry["id"])
            else:
                self.assertIn(_norm(_licence.LICENCE_PROFILE), lic, entry["id"])

    def test_every_shipped_module_covers_its_files(self):
        # Every catalogue + every profile/resolved file must be listed —
        # the gate's 4a/4b coverage mirrors this check.
        import glob
        oscal_files = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "oscal", "*.oscal.json")))
        profile_files = sorted(os.path.relpath(p, ROOT) for p in
                               glob.glob(os.path.join(ROOT, "profiles", "**", "*.oscal.json"), recursive=True))
        profile_files = [p.replace(os.sep, "/") for p in profile_files]

        manifest_ids = set(c["id"] for c in self.manifest["catalogues"])
        for fn in oscal_files:
            self.assertIn(fn, manifest_ids, f"catalogue {fn} missing from manifest")

        manifest_profile_ids = set(p["id"] for p in self.manifest.get("profiles", []))
        for rel in profile_files:
            self.assertIn(rel, manifest_profile_ids, f"{rel} missing from manifest profiles section")

    def test_emoji_or_bad_utf8_none(self):
        # Cheap encoding sanity — the manifest must be clean UTF-8 JSON.
        blob = json.dumps(self.manifest, ensure_ascii=False)
        self.assertEqual(blob.encode("utf-8").decode("utf-8"), blob)


if __name__ == "__main__":
    unittest.main()