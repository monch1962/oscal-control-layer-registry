#!/usr/bin/env python3
"""fetch_mastg_frontmatter.py — vendor the MASTG v2 test front-matter (machine
ids, maswe links, title, platform, type) from OWASP/mastg @ master's
tests-beta/ tree into data/masvs/mastg-tests-frontmatter.json.

tests-beta/ carries the MASTG V2 test set (the tests/ tree is the deprecated
V1-era set). The OUTPUT is the vendored source for
scripts/generate-masvs-catalog.py; the generator itself is deterministic and
reads only vendored files (never the network).

MASTG is CC BY-SA 4.0 — the vendored front-matter carries ids/titles/type/
maswe links only (no guide prose).
"""
import base64
import json
import os
import subprocess
import sys

import yaml

GROUPS = ["AUTH", "CODE", "CRYPTO", "NETWORK", "PLATFORM", "PRIVACY", "RESILIENCE", "STORAGE"]


def gh(args):
    return subprocess.run(["gh", "api"] + args, capture_output=True, text=True)


def main() -> int:
    tests = {}
    for plat in ["android", "ios"]:
        for g in GROUPS:
            r = gh([f"repos/OWASP/mastg/contents/tests-beta/{plat}/MASVS-{g}?ref=master", "--paginate", "--jq", ".[].name"])
            if r.returncode != 0 or not r.stdout.strip():
                continue
            for name in r.stdout.splitlines():
                if not name.startswith("MASTG-TEST-") or not name.endswith(".md"):
                    continue
                c = gh([f"repos/OWASP/mastg/contents/tests-beta/{plat}/MASVS-{g}/{name}?ref=master", "--jq", ".content"])
                if c.returncode != 0:
                    continue
                try:
                    raw = base64.b64decode(c.stdout.strip()).decode("utf-8", "replace")
                except Exception:
                    continue
                fm = {}
                if raw.startswith("---"):
                    body = raw.split("---", 2)
                    if len(body) >= 2:
                        try:
                            fm = yaml.safe_load(body[1]) or {}
                        except Exception:
                            fm = {}
                if not fm:
                    continue
                tests[name.replace(".md", "")] = {
                    "id": fm.get("id") or name.replace(".md", ""),
                    "platform": plat,
                    "title": fm.get("title", ""),
                    "type": fm.get("type", []),
                    "maswe": fm.get("maswe", []) if isinstance(fm.get("maswe"), list) else [],
                }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mastg-tests-frontmatter.json")
    json.dump(tests, open(out, "w"), indent=1, sort_keys=True)
    print(f"wrote {out}: {len(tests)} v2 tests")
    return 0


if __name__ == "__main__":
    sys.exit(main())