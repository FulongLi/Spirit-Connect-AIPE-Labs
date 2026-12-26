#!/usr/bin/env python3
"""Refuse a research topic whose evidence cannot be opened by the public.

Every evidence link (and the test-plan link, `hardware_stage_link`) of every topic in `_explorations/` that
points outside this site is requested
without credentials. A link that does not answer with a success status fails the check: a file in a
private repository answers "not found" to an anonymous reader, so it is not evidence a reader can
inspect. Links inside this site are checked by `tools/content_data.py`.

This needs the network, so it is a separate step of the build job and not part of `content_data.py`, which
stays offline and requires each link into a git host to name a commit. Run it by hand too before opening a
pull request that adds or changes evidence:

  python tools/check_evidence_urls.py
"""
from __future__ import annotations

import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content_data  # noqa: E402

ATTEMPTS = 3
TIMEOUT = 20
AGENT = "evidence-link-check"


def evidence_urls(root):
    """Return {url: [where, ...]} for the external evidence links of all topics."""
    found = {}
    for path in content_data.exploration_files(Path(root)):
        meta, _ = content_data.split_front_matter(path)
        name = path.relative_to(root).as_posix()
        plan = str((meta or {}).get("hardware_stage_link") or "")
        if plan.startswith("https://"):
            found.setdefault(plan, []).append(f"{name}: hardware_stage_link")
        for index, item in enumerate((meta or {}).get("evidence") or []):
            link = str(item.get("link") or "")
            if link.startswith("http://"):
                found.setdefault(link, []).append(f"{name}: evidence[{index}]: not https")
            elif link.startswith("https://"):
                found.setdefault(link, []).append(f"{name}: evidence[{index}]")
    return found


def fetch(url):
    """Return the final HTTP status of an anonymous GET, or a short text for a failed connection."""
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return f"no answer ({getattr(error, 'reason', error)})"


def check(urls, fetch=fetch, attempts=ATTEMPTS):
    errors = []
    for url, places in sorted(urls.items()):
        if url.startswith("http://"):
            errors.append(f"{places[0]}: {url}")
            continue
        answer = None
        for _ in range(attempts):
            answer = fetch(url)
            if isinstance(answer, int) and (answer < 500 and answer != 429):
                break
        if answer != 200:
            errors.append(f"{', '.join(places)}: {url} is not publicly reachable (answer: {answer})")
    return errors


def main():
    urls = evidence_urls(content_data.ROOT)
    errors = check(urls)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Evidence links verified: {len(urls)} external link(s) open without credentials")
    return 0


if __name__ == "__main__":
    sys.exit(main())
