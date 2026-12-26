"""Shared pieces of the figure scripts of research topic pages: the record of each figure
(_data/exploration_figures.yml), the figure frame with an optional note line, and reading a result file."""
import csv, hashlib, sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, both, head  # noqa: E402

REPOSITORY = "FulongLi/AIPE-Research"
RECORD = ROOT / "_data" / "exploration_figures.yml"
RECORD_HEADER = ("# Data figures of research topic pages, written by the scripts in tools/figures/. Do not edit by hand.\n"
                 "# Each names the repository, commit and result file it was drawn from, with the file's SHA-256.\n")


def rows_of(checkout, topic, name):
    """The rows of a result file of a topic and the file's SHA-256."""
    path = Path(checkout) / topic / "results" / name
    return list(csv.DictReader(path.open(encoding="utf-8"))), hashlib.sha256(path.read_bytes()).hexdigest()


def record(name, commit, script, **fields):
    data = (yaml.safe_load(RECORD.read_text(encoding="utf-8")) if RECORD.exists() else {}) or {}
    data[name] = dict(repository=REPOSITORY, commit=commit, script="tools/figures/" + script, **fields)
    RECORD.write_text(RECORD_HEADER + yaml.safe_dump(dict(sorted(data.items())), sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")


def frame(script, source, title, sub, svg, note, caption):
    return (head(script, source) + '<figure class="afig">\n  <h3>' + title + '</h3>\n  <p class="afig-sub">' + sub + "</p>\n  " + svg
            + ('\n  <p class="afig-note">' + note + "</p>" if note else "") + "\n  <figcaption>" + caption + "</figcaption>\n</figure>\n")


def legend(entries):
    """A swatch row under a chart whose lines cannot be named at their ends. entries: (colour index, zh, en, emphasised?)."""
    return ('<p class="afig-legend">' + "".join(
        f'<span class="afig-swatch"><i class="afig-b{c}"></i>' + ("<b>" if strong else "<span>") + both(zh, en) + ("</b>" if strong else "</span>") + "</span>"
        for c, zh, en, strong in entries) + "</p>")


def only(values, what):
    if len(set(values)) != 1:
        sys.exit(f"{what} is not one value: {sorted(set(values))}")
    return values[0]
