#!/usr/bin/env python3
"""Figures of the AIPE Sketcher project page: schematics drawn here by the tool itself.

The Registry pins no release of AIPE-Sketcher, only a commit; the checkout must be at that commit.

    git clone https://github.com/FulongLi/AIPE-Sketcher sk && git -C sk checkout <commit>
    python -m venv venv && venv/bin/pip install ./sk
    python tools/figures/sketcher.py --cli venv/bin/aipe-sketcher --checkout sk
"""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import bars  # noqa: E402
from common import ROOT, commit_at, both, figure, sample, thumb_image, write  # noqa: E402

COMMIT = "7e0539d68bff134b6f731efede46652e0966c9c9"
SCRIPT = "sketcher.py"
SOURCE = "AIPE-Sketcher at commit " + COMMIT[:7]
SHOWN = ("dab", "llc_resonant", "three_phase_inverter", "buck")
ORIGIN = {"en": "Drawn here by " + SOURCE + " from its own reference circuit. The check shows that the drawing matches the circuit description, not that the circuit is correct or safe. Click for full size.",
          "zh": "由 " + SOURCE + " 根据它自带的参考电路在本站绘制。检查只说明图与电路描述一致，不说明电路正确或安全。点击看原图。"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-Sketcher at the commit the Registry records")
    args = ap.parse_args()
    cli = str(Path(args.cli).resolve())
    commit_at(args.checkout, COMMIT)
    rec = dict(capability="aipe.sketch", release=None, commit=COMMIT, kind="computed", script="tools/figures/" + SCRIPT)
    out = ROOT / "assets/project-figures/sketcher"
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        run = lambda *a: subprocess.run([cli, *a], cwd=tmp, check=True, capture_output=True, text=True).stdout
        names = [l.split()[0] for l in run("examples", "--list").splitlines() if l.strip()]
        run("examples", "--all", "--ir-only", "-o", "ir")
        reports = {}
        for name in names:
            run("render", f"ir/{name}.json", "-o", "out")
            reports[name] = json.loads((Path(tmp) / "out" / f"{name}.report.json").read_text())
        for name in SHOWN:
            target = out / f"{name}.svg"
            shutil.copyfile(Path(tmp) / "out" / f"{name}.svg", target)
            write_record(f"pfig-sketcher-{name.replace('_', '-')}", **rec, command=f"aipe-sketcher examples {name} --ir-only -o ir; aipe-sketcher render ir/{name}.json -o out",
                         file=str(target.relative_to(ROOT)), sha256=hashlib.sha256(target.read_bytes()).hexdigest(), origin=ORIGIN)
    bad = [n for n, r in reports.items() if r["electrical_validation"]["status"] != "passed" or r["drawing_connectivity"]["status"] != "passed"]
    if bad:
        sys.exit(f"reference circuits that no longer pass their checks: {bad}")
    scores = sorted(((r["circuit"]["name"], r["layout"]["overall_score"]) for r in reports.values()), key=lambda x: -x[1])
    rows = [(n, s, str(s)) for n, s in scores]
    low = scores[-1]
    write("pfig-sketcher-scores", figure(
        SCRIPT, SOURCE,
        both(f"{len(scores)} 个参考电路全部通过连通性检查，版面评分从 {low[1]} 到 {scores[0][1]}",
             f"All {len(scores)} reference circuits pass the connectivity check; layout scores run from {low[1]} to {scores[0][1]}"),
        both("工具给自己画出的图打的版面评分，满分 100；电路名称为工具输出的英文原文", "The layout score the tool gives its own drawing, out of 100"),
        bars(rows, both("各参考电路版面评分的横向条形图。", "Horizontal bars of the layout score of each reference circuit."), 220),
        both(f"评分衡量图的整齐程度，不衡量电路的性能。在本站运行 {SOURCE} 得到：<code>aipe-sketcher render</code>。",
             f"The score rates how tidy the drawing is, not how the circuit performs. Run here with {SOURCE}: <code>aipe-sketcher render</code>.")))
    dab = reports["dab"]
    write_record("pfig-sketcher-scores", **rec, command="aipe-sketcher examples --all --ir-only -o ir; aipe-sketcher render ir/<name>.json -o out", values={
        "reference_circuits": len(scores), "all_pass_connectivity": True, "lowest_score": low[1], "highest_score": scores[0][1],
        "dab_components": dab["circuit"]["components"], "dab_nets": dab["circuit"]["nets"], "dab_score": dab["layout"]["overall_score"],
        "dab_candidates_evaluated": dab["layout"]["candidates_evaluated"], "scores": [{"circuit": n, "score": s} for n, s in scores]})
    shown = {"circuit": {k: dab["circuit"][k] for k in ("name", "components", "nets")}, "electrical_validation": {"status": dab["electrical_validation"]["status"]},
             "drawing_connectivity": {"status": dab["drawing_connectivity"]["status"]},
             "layout": {"overall_score": dab["layout"]["overall_score"], "candidates_evaluated": dab["layout"]["candidates_evaluated"], "faults": dab["layout"]["faults"]},
             "limitations": dab["limitations"]}
    write("pfig-sketcher-sample", sample(SCRIPT, SOURCE, json.dumps(shown, indent=2)))
    write_record("pfig-sketcher-sample", **rec, command="aipe-sketcher render ir/dab.json -o out")
    readme = " ".join((Path(args.checkout) / "README.md").read_text(encoding="utf-8").split())
    blocks = [{"host": "Claude Code", "commands": ["claude plugin marketplace add FulongLi/AIPE-Sketcher", "claude plugin install aipe-sketcher@aipe-sketcher"]},
              {"host": "Codex", "commands": ["codex plugin marketplace add FulongLi/AIPE-Sketcher", "codex plugin add aipe-sketcher@aipe-sketcher"]}]
    missing = [c for b in blocks for c in b["commands"] if f"`{c}`" not in readme]
    if missing:
        sys.exit(f"README no longer gives these commands: {missing}")
    write_record("pfig-sketcher-start", **{**rec, "kind": "released_output"}, source="README.md", values={"blocks": blocks})
    write("pthumb-sketcher", thumb_image(SCRIPT, SOURCE, "assets/project-figures/sketcher/buck.svg", "schematic"))
    write_record("pthumb-sketcher", **rec, command="aipe-sketcher render ir/buck.json -o out")


if __name__ == "__main__":
    main()
