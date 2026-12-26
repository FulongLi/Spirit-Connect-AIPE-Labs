"""Validate AIPE Explorations entries and the article ownership map.

  python tools/content_data.py --check

Explorations (_explorations/*.md, _explorations/zh/*.md) must:
  - use a status, evidence kinds and domains defined in the shared data files;
  - record the evidence their status claims (a status is never self-asserted);
  - contain the eight required sections, in order, in their own language;
  - carry the fields of the one page form (schema: 2): an introduction, the finding (a concept may have none),
    what is done and how each item was checked, what is still open in software, the limits, and the hardware
    stage, whose rows each carry a number, an instrument and an acceptance criterion;
  - pin every evidence link into a git host to a commit (tools/check_evidence_urls.py, a separate step of the build job
    because it needs the network, then checks that each link opens without credentials);
  - link only Hub artifacts that exist and pages that resolve in their language;
  - keep the same status as their translation, when one exists.

_data/blog-ownership.json must list every post exactly once, with an allowed
category, a destination for that category and a valid migration state; LEARN
posts name the Academy stage they map to, and migrated posts carry the canonical
Academy notice.
"""
from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPLORATIONS = "_explorations"
EXPLORATION_DATA = "_data/explorations.yml"
OWNERSHIP = "_data/blog-ownership.json"
LANGUAGES = ("en", "zh")
REQUIRED = ("title", "lang", "permalink", "translation_key", "status", "question", "description",
            "domains", "opened", "updated", "evidence", "hub", "ai_disclosure")

_spec = importlib.util.spec_from_file_location("hub_data", Path(__file__).with_name("hub_data.py"))
hub_data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hub_data)


def split_front_matter(path):
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if not text.startswith("---") or len(parts) != 3:
        return None, text
    return yaml.safe_load(parts[1]) or {}, parts[2]


def exploration_files(root):
    folder = root/EXPLORATIONS
    return sorted(folder.glob("*.md")) + sorted((folder/"zh").glob("*.md")) if folder.is_dir() else []


def hub_ids(hub):
    ids = set()
    for item in hub["artifacts"]:
        ids.update(item[key] for key in ("registry", "id", "academy") if key in item)
    return ids


GIT_HOSTS = ("https://github.com/", "https://raw.githubusercontent.com/")


def pinned(link):
    """An evidence link into a git host must name a commit, so the evidence cannot change under the page."""
    return not link.startswith(GIT_HOSTS) or bool(re.search(r"/[0-9a-f]{40}(/|$)", link))


def pinned_git_link(link):
    """A link into GitHub at a full commit."""
    return isinstance(link, str) and link.startswith(GIT_HOSTS) and pinned(link)


def validate_hardware_stage(meta, where, errors, form):
    """The hardware stage of a schema 2 topic: either rows, each a prediction a laboratory can confirm or refute,
    or one sentence saying that nothing needs hardware. A row without a number, an instrument and a criterion is
    refused, so the page cannot hand over a wish. Returns whether the stage is filled in."""
    before = len(errors)
    rows, note = meta.get("hardware_stage"), str(meta.get("hardware_stage_note") or "").strip()
    if not isinstance(rows, list):
        errors.append(f"{where}: schema 2 needs hardware_stage (a list; empty when nothing needs hardware)")
        return False
    if not rows:        # no rows yet (the page says they are to be defined), or a note that nothing needs hardware
        return bool(note)
    number = lambda v: type(v) in (int, float)
    filled = lambda v: isinstance(v, str) and bool(v.strip())
    chars = form["limits_chars"]

    def short(label, name, value, limit):
        if isinstance(value, str) and len(value.strip()) > limit:
            errors.append(f"{label}: {name} is {len(value.strip())} characters (at most {limit}); put the detail in the full record or the test plan")

    if len(rows) > form["max_hardware_rows"]:
        errors.append(f"{where}: hardware_stage has {len(rows)} rows (at most {form['max_hardware_rows']}); the rest belongs in the test plan")
    ids = []
    for index, row in enumerate(rows):
        label = f"{where}: hardware_stage[{index}]"
        if not isinstance(row, dict):
            errors.append(f"{label}: must be a mapping")
            continue
        ids.append(row.get("id"))
        if not filled(row.get("id")) or not re.fullmatch(r"H[1-9][0-9]?", row["id"]):
            errors.append(f"{label}: id must be H1, H2, ...")
        for field in ("prediction", "quantity", "operating_point", "build", "measurement"):
            if not filled(row.get(field)):
                errors.append(f"{label}: {field} is missing")
            short(label, field, row.get(field), chars[field])
        predicted = row.get("predicted") if isinstance(row.get("predicted"), dict) else {}
        unit = predicted.get("unit")
        if not all(number(predicted.get(f)) for f in ("value", "low", "high")) or "unit" not in predicted or not isinstance(unit, str):
            errors.append(f"{label}: predicted needs a number: value, low, high and unit (an empty unit for a ratio)")
        elif unit.strip() == "1":
            errors.append(f"{label}: a ratio has an empty unit, not \"1\"")
        elif not predicted["low"] <= predicted["value"] <= predicted["high"] or predicted["low"] == predicted["high"]:
            errors.append(f"{label}: predicted needs low <= value <= high and a band wider than zero")
        if not filled(predicted.get("dominated_by")):
            errors.append(f"{label}: predicted.dominated_by must say what dominates the band")
        short(label, "predicted.dominated_by", predicted.get("dominated_by"), chars["dominated_by"])
        instrument = row.get("instrument") if isinstance(row.get("instrument"), dict) else {}
        if not filled(instrument.get("class")) or not filled(instrument.get("requirement")):
            errors.append(f"{label}: instrument needs its class and the accuracy or bandwidth required")
        short(label, "instrument.class", instrument.get("class"), chars["instrument_class"])
        short(label, "instrument.requirement", instrument.get("requirement"), chars["instrument_requirement"])
        criterion = row.get("criterion") if isinstance(row.get("criterion"), dict) else {}
        if not all(filled(criterion.get(f)) for f in ("confirmed", "refuted", "inconclusive")):
            errors.append(f"{label}: criterion needs confirmed, refuted and inconclusive, written now")
        for name in ("confirmed", "refuted", "inconclusive"):
            short(label, f"criterion.{name}", criterion.get(name), chars["criterion"])
    if len(set(ids)) != len(ids):
        errors.append(f"{where}: hardware_stage ids must be unique")
    if note:
        errors.append(f"{where}: hardware_stage_note is for a topic with no rows")
    return len(errors) == before


def validate_explorations(root, hub, errors):
    data = hub_data.load_yaml(root, EXPLORATION_DATA)
    statuses = {s["key"]: s for s in data["statuses"]}
    kinds = {k["key"]: k for k in data["evidence_kinds"]}
    domains = {d["key"] for d in hub["domains"]}
    artifacts = hub_ids(hub)
    lessons = hub_data.academy_lessons(root)
    paths = hub_data.public_paths(root)
    for status in statuses.values():
        for field in ("label", "summary"):
            if set(status.get(field, {})) != set(LANGUAGES):
                errors.append(f"{EXPLORATION_DATA} status {status['key']}: {field} needs en and zh")
    pairs = {}
    for path in exploration_files(root):
        where = path.relative_to(root).as_posix()
        meta, body = split_front_matter(path)
        if meta is None:
            errors.append(f"{where}: missing front matter")
            continue
        missing = [field for field in REQUIRED if field not in meta]
        if missing:
            errors.append(f"{where}: missing {', '.join(missing)}")
            continue
        lang = meta["lang"]
        expected_lang = "zh" if path.parent.name == "zh" else "en"
        if lang != expected_lang:
            errors.append(f"{where}: lang must be {expected_lang} for this folder")
        prefix = "/zh/frontiers/" if expected_lang == "zh" else "/frontiers/"
        if meta["permalink"] != f"{prefix}{path.stem}/":
            errors.append(f"{where}: permalink must be {prefix}{path.stem}/")
        if meta["translation_key"] != path.stem:
            errors.append(f"{where}: translation_key must match the file name {path.stem}")
        for field in ("opened", "updated"):
            if not isinstance(meta[field], datetime.date):
                errors.append(f"{where}: {field} must be a date (YYYY-MM-DD)")
        if isinstance(meta["opened"], datetime.date) and isinstance(meta["updated"], datetime.date) and meta["updated"] < meta["opened"]:
            errors.append(f"{where}: updated precedes opened")
        topics = meta.get("topics", [])
        if not isinstance(topics, list) or not all(isinstance(topic, str) and topic.strip() for topic in topics):
            errors.append(f"{where}: topics must be a list of non-empty labels")
        unknown = set(meta["domains"] or []) - domains
        if not meta["domains"] or unknown:
            errors.append(f"{where}: needs known engineering domains (unknown: {sorted(unknown)})")

        # Evidence: every item is well formed, and the status is backed by it.
        recorded = set()
        for index, item in enumerate(meta["evidence"] or []):
            label = f"{where}: evidence[{index}]"
            kind = kinds.get(item.get("kind"))
            if not kind:
                errors.append(f"{label}: unknown kind {item.get('kind')}")
                continue
            recorded.add(kind["key"])
            if not item.get("summary") or not isinstance(item.get("date"), datetime.date):
                errors.append(f"{label}: needs a summary and a date")
            if kind.get("link") and not item.get("link"):
                errors.append(f"{label}: {kind['key']} evidence must link to its files or data")
            if kind.get("dataset"):
                dataset = item.get("dataset") if isinstance(item.get("dataset"), dict) else {}
                absent = [f for f in ("name", "source", "licence") if not str(dataset.get(f) or "").strip()]
                if absent:
                    errors.append(f"{label}: {kind['key']} evidence must name the data set ({', '.join(absent)} missing)")
            if kind.get("reviewer") and not item.get("reviewer"):
                errors.append(f"{label}: human-review evidence must name the reviewer")
            if item.get("link") and not str(item["link"]).startswith("http") and not hub_data.resolves(item["link"], paths):
                errors.append(f"{label}: unresolved link {item['link']}")
            if item.get("link") and not pinned(str(item["link"])):
                errors.append(f"{label}: link {item['link']} must name a commit (40 characters), not a branch")
        status = statuses.get(meta["status"])
        if not status:
            errors.append(f"{where}: unknown status {meta['status']}")
        else:
            lacking = set(status.get("requires", [])) - recorded
            if lacking:
                errors.append(f"{where}: status {meta['status']} needs recorded {', '.join(sorted(lacking))} evidence")
            if status.get("requires_any") and not recorded & set(status["requires_any"]):
                errors.append(f"{where}: status {meta['status']} needs one of {', '.join(status['requires_any'])} evidence")
        if meta.get("featured") and not recorded:
            errors.append(f"{where}: only explorations with recorded evidence can be featured")

        # One form for every topic (schema: 2): introduction, result, where it stands, limits, hardware stage.
        form = data["second_form"]
        chars = form["limits_chars"]
        if meta.get("schema") != 2:
            errors.append(f"{where}: every topic uses schema: 2")
        hardware_filled = validate_hardware_stage(meta, where, errors, form)
        if "hardware_stage_link" in meta:
            if not pinned_git_link(meta["hardware_stage_link"]):
                errors.append(f"{where}: hardware_stage_link must be a link into GitHub at a full commit (40 characters)")
            if not meta.get("hardware_stage"):
                errors.append(f"{where}: hardware_stage_link needs hardware rows")

        def text_field(name, limit, required=True):
            text = meta.get(name)
            if not isinstance(text, str) or not text.strip():
                if required:
                    errors.append(f"{where}: {name} is missing")
            elif len(text.strip()) > limit:
                errors.append(f"{where}: {name} is {len(text.strip())} characters (at most {limit})")

        text_field("intro", chars["intro"])
        text_field("limits", form["summary_limit"])
        text_field("finding", chars["finding"], required=meta["status"] != form["no_result_status"])
        if "done" in meta:
            errors.append(f"{where}: done is replaced by done_items")
        items = meta.get("done_items")
        low, high = form["done_items"]
        if not isinstance(items, list) or not low <= len(items) <= high:
            errors.append(f"{where}: done_items needs {low} to {high} rows")
        else:
            for index, item in enumerate(items):
                item = item if isinstance(item, dict) else {}
                for name, limit in (("text", chars["done_text"]), ("check", chars["done_check"])):
                    value = item.get(name)
                    if not isinstance(value, str) or not value.strip():
                        errors.append(f"{where}: done_items[{index}]: {name} is missing (say how it was checked, or that it was not)")
                    elif len(value.strip()) > limit:
                        errors.append(f"{where}: done_items[{index}]: {name} is {len(value.strip())} characters (at most {limit})")
        todo = meta.get("open_software")
        complete = meta.get("software_stage_complete") is True
        if not isinstance(todo, list) or len(todo) > form["open_software_max"]:
            errors.append(f"{where}: open_software must be a list of at most {form['open_software_max']} rows (empty when the software stage is complete)")
        else:
            for index, row in enumerate(todo):
                if not isinstance(row, str) or not row.strip():
                    errors.append(f"{where}: open_software[{index}] is empty")
                elif len(row.strip()) > chars["open_software"]:
                    errors.append(f"{where}: open_software[{index}] is {len(row.strip())} characters (at most {chars['open_software']})")
            if not todo and not complete:
                errors.append(f"{where}: open_software is empty, which says the software stage is complete; set software_stage_complete or list what is open")
            if todo and complete:
                errors.append(f"{where}: software_stage_complete with open_software rows; one of the two is wrong")
        if data["hardware_section"][lang] in re.findall(r"^## (.+)$", body, flags=re.M):
            errors.append(f"{where}: the hardware stage is shown by the page from hardware_stage; remove the section from the body")
        if meta.get("software_stage_complete") not in (None, True, False):
            errors.append(f"{where}: software_stage_complete must be true or false")
        if meta.get("software_stage_complete") is True:
            if not recorded & set(data["software_stage"]["needs_any"]):
                errors.append(f"{where}: software_stage_complete needs one of {', '.join(data['software_stage']['needs_any'])} evidence")
            if not hardware_filled:
                errors.append(f"{where}: software_stage_complete needs the hardware stage filled in")
        for name in meta.get("figures") or []:
            if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*\.html", name) or not (root/"_includes"/name).is_file():
                errors.append(f"{where}: figure {name} is not a file in _includes/")

        # Body: the eight sections, in order, in the entry's language.
        headings = [h.strip() for h in re.findall(r"^## (.+)$", body, flags=re.M)]
        required = list(data["sections"].get(lang, []))
        positions = [headings.index(h) if h in headings else -1 for h in required]
        absent = [h for h, p in zip(required, positions) if p < 0]
        if absent:
            errors.append(f"{where}: missing sections {absent}")
        elif positions != sorted(positions):
            errors.append(f"{where}: required sections are out of order")

        # Links: Hub artifacts exist; background reading resolves in the same language.
        hub_links = meta["hub"] or {}
        for role in ("uses", "produces"):
            for ident in hub_links.get(role) or []:
                if ident not in artifacts:
                    errors.append(f"{where}: hub.{role} {ident} is not placed in _data/hub.yml")
        for link in meta.get("learn") or []:
            url = link.get("url", "")
            if not link.get("title") or not url:
                errors.append(f"{where}: learn links need a title and url")
                continue
            if not hub_data.resolves(url, paths):
                errors.append(f"{where}: unresolved learn URL {url}")
            lesson = lessons.get(url)
            other_language = lesson.get("lang", "en") != lang if lesson else (url.startswith("/zh/") != (lang == "zh"))
            if other_language:
                errors.append(f"{where}: learn URL {url} is not in {lang}")
        pairs.setdefault(meta["translation_key"], {})[lang] = (where, (meta["status"], bool(meta.get("software_stage_complete"))))
    for key, versions in pairs.items():
        states = {status for _, status in versions.values()}
        if len(states) > 1:
            errors.append(f"exploration {key}: translations disagree on status {sorted(str(state[0]) for state in states)}"
                          + (" or on software_stage_complete" if len({state[0] for state in states}) == 1 else ""))


def validate_ownership(root, academy, errors):
    ownership = json.loads((root/OWNERSHIP).read_text(encoding="utf-8"))
    categories = set(ownership["allowed_categories"])
    if set(ownership.get("destinations", {})) != categories:
        errors.append(f"{OWNERSHIP}: destinations must cover {sorted(categories)}")
    stages = {stage["key"] for stage in academy["stages"]}
    states = set(ownership.get("migration_states", {}))
    posts = {path.relative_to(root).as_posix() for path in (root/"_posts").rglob("*.md")}
    listed = {}
    for entry in ownership["posts"]:
        where = f"{OWNERSHIP} {entry['source']}"
        listed[entry["source"]] = listed.get(entry["source"], 0) + 1
        if entry["category"] not in categories:
            errors.append(f"{where}: unknown category {entry['category']}")
        if entry.get("migration_status") not in states:
            errors.append(f"{where}: unknown migration_status {entry.get('migration_status')}")
        if entry["category"] == "LEARN" and entry.get("academy_stage") not in stages:
            errors.append(f"{where}: LEARN posts need an academy_stage from _data/academy.yml")
        source = root/entry["source"]
        if not source.is_file():
            continue
        meta, _ = split_front_matter(source)
        if (meta or {}).get("lang", "en") != entry["language"]:
            errors.append(f"{where}: language does not match the post")
        if entry.get("migration_status") == "migrated":
            if entry["canonical_owner"] == "Spirit-Connect-AIPE-Labs" or not (meta or {}).get("academy_source"):
                errors.append(f"{where}: migrated posts need an external canonical owner and an academy_source notice")
    for source in sorted(posts - set(listed)):
        errors.append(f"{OWNERSHIP}: {source} is not classified")
    for source, count in listed.items():
        if count != 1:
            errors.append(f"{OWNERSHIP}: {source} is listed {count} times")
        if source not in posts:
            errors.append(f"{OWNERSHIP}: {source} does not exist")


def validate(root=ROOT):
    """Return a list of errors for Explorations and the ownership map."""
    errors = []
    hub = hub_data.load_yaml(root, hub_data.HUB)
    validate_explorations(root, hub, errors)
    validate_ownership(root, hub_data.load_yaml(root, hub_data.ACADEMY), errors)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", required=True, help="validate without writing")
    parser.parse_args()
    errors = validate()
    if errors:
        parser.exit(1, "".join(f"error: {error}\n" for error in errors))
    print("Content verified: Explorations evidence, sections and links; article ownership map")


if __name__ == "__main__":
    main()
