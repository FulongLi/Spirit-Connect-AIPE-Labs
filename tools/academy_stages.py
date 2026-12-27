#!/usr/bin/env python3
"""Rebuild the lesson lists of the Academy stages in _data/academy.yml from the curriculum map.

  python tools/academy_stages.py --write    after a course sync
  python tools/academy_stages.py --check    fails when a list is not what the map gives

A stage lists the lesson pages of its subject in the map's order (module by module, each English lesson
followed by its Chinese twin), so that every lesson page belongs to its stage. An entry of the old list that
the map does not hold keeps its place after the entry it followed. Only the `lessons:` blocks are rewritten;
the rest of the file, comments included, is left as it is.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
STAGES = ROOT / "_data" / "academy.yml"
MAP = ROOT / "_data" / "curriculum_map.json"


def map_order():
    order = {}
    for subject in json.loads(MAP.read_text(encoding="utf-8"))["subjects"]:
        urls = []
        for module in subject["modules"]:
            en = [l["url"] for l in module["lessons"]["en"] if l["url"].startswith("/academy/")]
            zh = [l["url"] for l in module["lessons"]["zh"] if l["url"].startswith("/academy/")]
            pairs = [u for pair in zip(en, zh) for u in pair] if len(en) == len(zh) else en + zh
            urls += [u for u in pairs if u not in urls]
        order[subject["domain"]] = urls
    return order


def rebuilt(text):
    order = map_order()
    changed = []
    for stage in yaml.safe_load(text)["stages"]:
        old = stage.get("lessons") or []
        new = list(order.get(stage["key"], []))
        for index, url in enumerate(old):
            if url not in new:
                before = next((p for p in reversed(old[:index]) if p in new), None)
                new.insert(new.index(before) + 1 if before else 0, url)
        if new == old:
            continue
        changed.append(stage["key"])
        at = text.index(f"    key: {stage['key']}\n")
        empty = text.find("    lessons: []\n", at)
        block = text.find("    lessons:\n", at)
        if empty != -1 and (block == -1 or empty < block):          # an empty list written inline
            text = text[:empty] + "    lessons:\n" + text[empty + len("    lessons: []\n"):]
            block = empty
        start = block + len("    lessons:\n")
        end = start
        while text[end:end + 8] == "      - ":
            end = text.index("\n", end) + 1
        text = text[:start] + "".join(f"      - {u}\n" for u in new) + text[end:]
    return text, changed


def main():
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = ap.parse_args()
    text = STAGES.read_text(encoding="utf-8")
    new, changed = rebuilt(text)
    if args.check:
        if changed:
            print(f"error: the lesson lists of {', '.join(changed)} in _data/academy.yml differ from the curriculum map; run tools/academy_stages.py --write", file=sys.stderr)
            return 1
        print("Academy stage lists follow the curriculum map")
        return 0
    STAGES.write_text(new, encoding="utf-8")
    print("rewrote the lesson lists of: " + (", ".join(changed) or "none"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
