"""The record of every data figure on the project pages: _data/project_figures.yml.

One entry per figure: which capability and release it comes from, the commit of that release, whether it
was computed here by running the release (`computed`) or copied unchanged from the release's example output
(`released_output`), the script and command, and for copied files their path in the repository and SHA-256.
"""
from pathlib import Path
import yaml

PATH = Path(__file__).resolve().parents[2] / "_data" / "project_figures.yml"
HEADER = ("# Data figures of the project pages, written by the scripts in tools/figures/. Do not edit by hand.\n"
          "# tests/test_sync.py fails when a figure's release differs from the release the Registry pins.\n")


def write_record(name, **fields):
    data = yaml.safe_load(PATH.read_text(encoding="utf-8")) if PATH.exists() else {}
    data = data or {}
    data[name] = fields
    PATH.write_text(HEADER + yaml.safe_dump(dict(sorted(data.items())), sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")
