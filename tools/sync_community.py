"""Copy the curated community request list from a pinned AIPE-Community checkout.

The list is curated in AIPE-Labs/AIPE-Community (requests/requests.yaml) and published there as
generated/requests.json, format aipe.community/requests/1. The site shows that file and nothing else from the
repository: raw posts are never read, copied or shown here.

Managed outputs (never edited by hand):
  community/requests.json          the pinned file, byte for byte, served at /community/requests.json
  _data/community_requests.json    the same bytes, where Liquid can read them for /community/
  _data/community_lock.json        repository, commit and SHA-256 of the file

The pin is _data/community_pin.yml (repository, commit). A sync refuses a checkout that is not exactly that
commit of that repository, unmodified. --check verifies the committed copies without the checkout.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import yaml

from sync_ecosystem import ROOT, digest, encode_json, provenance

PIN = "_data/community_pin.yml"
LOCK = "_data/community_lock.json"
SERVED = "community/requests.json"
DATA = "_data/community_requests.json"
SCHEMA = "aipe.community/requests/1"
STATUSES = ("received", "accepted", "in_progress", "released", "declined", "duplicate")
KINDS = ("feature", "data", "correction", "documentation", "question")
POST = re.compile(r"https://github\.com/AIPE-Labs/AIPE-Community/discussions/[1-9][0-9]*")
ENTRY_KEYS = {"id", "title", "summary", "summary_zh", "kind", "capabilities", "capabilities_note", "sources",
              "status", "decision", "duplicate_of", "release", "updated"}


def community_pin(site=ROOT):
    path = Path(site) / PIN
    if not path.is_file():
        raise ValueError(f"Missing {PIN}")
    pin = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("community") or {}
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", str(pin.get("repository", ""))) or not re.fullmatch(r"[0-9a-f]{40}", str(pin.get("commit", ""))):
        raise ValueError(f"{PIN} needs community: {{repository, commit}}")
    return pin


def check_pin(checkout, site=ROOT):
    """The checkout must be exactly the pinned commit of the pinned repository, unmodified."""
    pin, found = community_pin(site), provenance(checkout)
    if found["revision"] != pin["commit"]:
        raise ValueError(f"AIPE-Community checkout is at {found['revision']}; {PIN} pins {pin['commit']}")
    if found["dirty"] or found["checkout_repository"] != pin["repository"]:
        raise ValueError(f"AIPE-Community checkout must be an unmodified clone of {pin['repository']}")
    return pin


def validate(data):
    """What the page relies on. The format's own rules are AIPE-Community's; an unknown shape is an error here,
    never a guess, and nothing that could carry a person's name or address is accepted beyond the format."""
    text = data.decode("utf-8")
    if "{%" in text or "{{" in text or text.lstrip("﻿ \t\r\n").startswith("---"):
        raise ValueError("requests.json would be processed by Jekyll")
    document = json.loads(text)
    if document.get("schema") != SCHEMA or not isinstance(document.get("requests"), list):
        raise ValueError(f"requests.json is not {SCHEMA}")
    seen = set()
    for entry in document["requests"]:
        ident = entry.get("id")
        if not re.fullmatch(r"REQ-[0-9]{4,}", str(ident)) or ident in seen:
            raise ValueError(f"requests.json: bad or repeated id {ident}")
        seen.add(ident)
        if set(entry) - ENTRY_KEYS:
            raise ValueError(f"requests.json: {ident} has fields this site does not know: {sorted(set(entry) - ENTRY_KEYS)}")
        if entry.get("status") not in STATUSES or entry.get("kind") not in KINDS:
            raise ValueError(f"requests.json: {ident} has an unknown status or kind")
        for field in ("title", "summary", "updated"):
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                raise ValueError(f"requests.json: {ident} lacks {field}")
        for field in ("title", "summary", "summary_zh", "decision", "capabilities_note"):
            if "@" in str(entry.get(field, "")):
                raise ValueError(f"requests.json: {ident} {field} contains an address")
        if not isinstance(entry.get("capabilities"), list) or not entry.get("sources"):
            raise ValueError(f"requests.json: {ident} lacks capabilities or sources")
        for source in entry["sources"]:
            if source.get("channel") == "discussion":
                if set(source) != {"channel", "number", "url", "date"} or not POST.fullmatch(str(source["url"])):
                    raise ValueError(f"requests.json: {ident} has a source that is not an AIPE-Community discussion")
            elif source.get("channel") != "email" or set(source) != {"channel", "date"}:
                raise ValueError(f"requests.json: {ident} has an unknown source")
        release = entry.get("release")
        if release is not None and (set(release) != {"repository", "tag"} or not re.fullmatch(r"[\w.-]+/[\w.-]+", str(release["repository"])) or not re.fullmatch(r"[\w.+-]+", str(release["tag"]))):
            raise ValueError(f"requests.json: {ident} has a malformed release")
    return document


def make_plan(checkout, pin):
    data = (Path(checkout) / "generated/requests.json").read_bytes()
    validate(data)
    lock = {"schema_version": "0.1.0", "source": {"repository": pin["repository"], "revision": pin["commit"], "file": "generated/requests.json"},
            "format": SCHEMA, "sha256": digest(data), "artifacts": [SERVED, DATA]}
    return {SERVED: data, DATA: data, LOCK: encode_json(lock)}


def verify(site=ROOT):
    site = Path(site)
    pin = community_pin(site)
    lock = json.loads((site / LOCK).read_text(encoding="utf-8"))
    if lock["source"]["repository"] != pin["repository"] or lock["source"]["revision"] != pin["commit"]:
        raise ValueError(f"{LOCK} does not record the commit that {PIN} pins; run the sync")
    for relative in (SERVED, DATA):
        data = (site / relative).read_bytes()
        if digest(data) != lock["sha256"]:
            raise ValueError(f"Community request list drift: {relative}")
        validate(data)
    return lock


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--community", type=Path, help="checkout of AIPE-Community at the pinned commit")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        if args.check:
            lock = verify()
            print(f"Verified the community request list at {lock['source']['revision'][:7]}")
        elif args.community:
            plan = make_plan(args.community, check_pin(args.community))
            for relative, content in plan.items():
                target = ROOT / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
            print(f"Synced the community request list ({len(json.loads(plan[SERVED])['requests'])} requests)")
        else:
            parser.error("Provide --community, or --check")
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"error: {exc}\n")


if __name__ == "__main__":
    main()
