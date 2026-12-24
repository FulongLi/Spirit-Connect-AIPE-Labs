#!/usr/bin/env python3
"""Figures of the AIPE Semiconductor Database page: counts only, from the release's own listing.

No device value is shown on the site: the manufacturers keep their rights in the data (see the rights block
of the page). The listing gives part identity, collection and rights status, which is what is counted here.

    python -m venv venv && venv/bin/pip install "aipe-devices @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@<tag>"
    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-Semiconductor-Database sdb
    python tools/figures/semiconductor_database.py --cli venv/bin/aipe-devices --checkout sdb
"""
import argparse, json, re, subprocess, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import bars  # noqa: E402
from common import commit_of, json_of, both, figure, sample, thumb_bars, write  # noqa: E402

RELEASE = "v3.6.0"
SCRIPT = "semiconductor_database.py"
SOURCE = "AIPE-Semiconductor-Database " + RELEASE


def listing(cli, collection):
    out = subprocess.run([cli, "devices", "--collection", collection, "--limit", "100000"], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-Semiconductor-Database at the release tag")
    args = ap.parse_args()
    cli = str(Path(args.cli).resolve())
    commit = commit_of(args.checkout, RELEASE)
    rec = dict(capability="aipe.semiconductor-database", release=RELEASE, commit=commit, kind="computed", script="tools/figures/" + SCRIPT)
    test = subprocess.run([cli, "self-test"], capture_output=True, text=True).stdout
    if not json.loads(test[test.index("{"):])["ok"]:
        sys.exit("self-test failed")
    canonical, candidates, datasheet = (listing(cli, c) for c in ("canonical", "candidate", "datasheet"))
    # Review statuses this script knows. None of them means that a person read the record; a status it does
    # not know stops the script, so "reviewed by a person" can never be counted by accident.
    machine = {"unreviewed", "machine_transcribed", "sample_checked"}
    statuses = Counter(r["review_status"] for r in canonical + candidates + datasheet)
    if set(statuses) - machine:
        sys.exit(f"review statuses not classified in this script: {set(statuses) - machine}")
    measured = [r for r in canonical + candidates + datasheet if any("measure" in c for c in r["data_classes"])]
    makers = Counter(r["manufacturer"] for r in datasheet).most_common()
    rows = [(m, n, str(n)) for m, n in makers]
    write("pfig-semidb-makers", figure(
        SCRIPT, SOURCE,
        both(f"{len(datasheet)} 条数据手册记录来自 {len(makers)} 家厂商，其中 {makers[0][0]} 最多", f"The {len(datasheet)} datasheet records come from {len(makers)} manufacturers, most of them from {makers[0][0]}"),
        both("各厂商的数据手册记录数；由机器从数据手册转录，未经人工复核", "Datasheet records per manufacturer; transcribed by machine from datasheets, not reviewed by a person"),
        bars(rows, both("各厂商数据手册记录数的横向条形图。", "Horizontal bars of the number of datasheet records per manufacturer."), 160),
        both(f"这里只统计记录的数量，不展示任何器件数值：数据的权利属于各厂商（见下方“数据权利”）。{SOURCE}，<code>aipe-devices devices --collection datasheet</code>。",
             f"Only the number of records is counted here; no device value is shown, because the manufacturers keep their rights in the data (see the rights block below). {SOURCE}, <code>aipe-devices devices --collection datasheet</code>.")))
    register = json.loads((Path(args.checkout) / "data/manufacturers.json").read_text(encoding="utf-8"))["manufacturers"]
    placeholders = sum(m["status"] == "placeholder" for m in register)
    kinds = Counter((r["technology"], r["integration"]) for r in datasheet)
    write_record("pfig-semidb-makers", **rec, command="aipe-devices self-test; aipe-devices devices --collection <canonical|candidate|datasheet> --limit 100000", values={
        "model_records": len(canonical), "model_discrete": sum(r["integration"] == "discrete" for r in canonical),
        "model_modules": sum(r["integration"] == "module" for r in canonical), "model_makers": sorted({r["manufacturer"] for r in canonical}),
        "candidate_records": len(candidates), "register_makers": len(register), "placeholder_makers": placeholders, "datasheet_records": len(datasheet), "datasheet_makers": len(makers),
        "laboratory_measurements": len(measured), "reviewed_by_person": 0, "machine_transcribed": statuses["machine_transcribed"], "sample_checked": statuses["sample_checked"],
        "makers": [{"name": m, "records": n} for m, n in makers],
        "datasheet_by_kind": {f"{t} {i}": n for (t, i), n in kinds.most_common()}})
    one = next(r for r in canonical if r["part_number"] == "C3M0040120K")
    write("pfig-semidb-sample", sample(SCRIPT, SOURCE, json.dumps([one], indent=2)))
    write_record("pfig-semidb-sample", **rec, command="aipe-devices devices --query C3M0040120K")
    write("pthumb-semiconductor-database", thumb_bars(SCRIPT, SOURCE, [n for _, n in makers[:5]]))
    write_record("pthumb-semiconductor-database", **rec, command="aipe-devices devices --collection datasheet --limit 100000")


if __name__ == "__main__":
    main()
