"""Render /community/ with a non-empty request list and check the result.

The deployed list may be empty, so the non-empty rendering is tested here with tests/fixtures/community-requests.json:
a copy of the site is built with that file in place of _data/community_requests.json, into a temporary directory.
Nothing from the fixture is deployed (the fixture lives under tests/, which Jekyll excludes, and the build check
fails if the word FIXTURE reaches the site).
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from sync_community import validate  # noqa: E402

fixture = (ROOT / "tests/fixtures/community-requests.json").read_bytes()
entries = validate(fixture)["requests"]
with tempfile.TemporaryDirectory() as folder:
    source, site = Path(folder) / "source", Path(folder) / "site"
    shutil.copytree(ROOT, source, ignore=shutil.ignore_patterns(".git", "_site", ".jekyll-cache", "node_modules", "vendor", ".ecosystem-sources", "__pycache__"))
    (source / "_data/community_requests.json").write_bytes(fixture)
    built = subprocess.run(["bundle", "exec", "jekyll", "build", "--strict_front_matter", "--source", str(source), "--destination", str(site), "--quiet"],
                           cwd=ROOT, capture_output=True, text=True)
    if built.returncode:
        raise SystemExit(f"Fixture build failed:\n{built.stdout}\n{built.stderr}")
    for prefix, labels in (("", {"released": "Released", "declined": "Declined", "duplicate": "Duplicate", "received": "Received"}),
                           ("zh/", {"released": "已发布", "declined": "未采纳", "duplicate": "重复", "received": "已收到"})):
        page = (site / prefix / "community/index.html").read_text(encoding="utf-8")
        if "{%" in page or "community-empty" in page or page.count('class="card community-request"') != len(entries):
            raise SystemExit(f"/{prefix}community/ does not render every entry of a non-empty list")
        if "<script>alert(1)</script>" in page or "&lt;script&gt;alert(1)&lt;/script&gt;" not in page:
            raise SystemExit(f"/{prefix}community/ does not escape entry text")
        for entry in entries:
            if f'id="{entry["id"].lower()}"' not in page or f">{labels[entry['status']]}<" not in page:
                raise SystemExit(f"/{prefix}community/ lacks {entry['id']} or its status")
            for source_ in entry["sources"]:
                if source_["channel"] == "discussion" and f'href="{source_["url"]}"' not in page:
                    raise SystemExit(f"/{prefix}community/ does not link the post of {entry['id']}")
        for needle in ("AIPE Magnetics Database", "<code>aipe.unknown-capability</code>", "FIXTURE no sub-project covers gate drivers.",
                       'href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/releases/tag/v0.6.0"', 'href="#req-0001"', "2026-12-22",
                       "FIXTURE out of scope for now."):
            if needle not in page:
                raise SystemExit(f"/{prefix}community/ lacks {needle}")
    if "FIXTURE 某纳米晶" not in (site / "zh/community/index.html").read_text(encoding="utf-8") or "FIXTURE 某纳米晶" in (site / "community/index.html").read_text(encoding="utf-8"):
        raise SystemExit("The Chinese summary must show on the Chinese page only")
    if json.loads((site / "community/requests.json").read_text(encoding="utf-8"))["requests"]:
        raise SystemExit("The served requests.json must stay the pinned file, not the fixture")
print(f"Community page renders a non-empty list ({len(entries)} fixture entries, both languages)")
