#!/usr/bin/env python3
"""Figures of the AIPE Sketcher project page: drawings made here by the released tool from its own examples.

    git clone --branch v0.4.0 https://github.com/FulongLi/AIPE-Sketcher sk
    python -m venv venv && venv/bin/pip install ./sk
    python tools/figures/sketcher.py --cli venv/bin/aipe-sketcher --checkout sk

Every example the tool lists is drawn and must pass its read-back. The drawings shown are made twice, in the
tool's light style: once as they are, and once as its narrow edition for the width a drawing has on this page
on a 390 px phone (NARROW_PX). An example the tool refuses at that width cannot be shown.
"""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from common import ROOT, cli_at, commit_of, both, head, sample, thumb_image, write  # noqa: E402

RELEASE = "v0.4.0"
SCRIPT = "sketcher.py"
SOURCE = "AIPE-Sketcher " + RELEASE
NARROW_PX = 284        # the drawing column of the page at 390 px is 281 px wide
SHOWN = ("three_phase_source_load", "single_line_feeder_protection", "block_cascaded_speed_current", "phasor_line_voltage_drop")
THUMB = "buck"
SAMPLE = "single_line_feeder_protection"
ORIGIN = {"en": "Drawn here by " + SOURCE + " from its own example. Click for full size.",
          "zh": "由 " + SOURCE + " 根据它自带的例子在本站绘制。点击看原图。"}
# What the read-back of each kind proves, from the tool's README and docs/design-0.4.0.md.
KINDS = [
    ("converter", ("Circuit schematics", "电路原理图"),
     ("The connections read from the drawn wires equal those described.", "从画出的导线读回的连接关系与描述一致。")),
    ("single_line", ("Single-line diagrams", "单线图"),
     ("The connections are equal, with each busbar as one node, and every switch stands open or closed as described.",
      "以每条母线为一个节点，连接关系一致；每个开关的分合状态与描述一致。")),
    ("block", ("Control block diagrams", "控制框图"),
     ("Every arrow has the source, the sinks and the signs described.", "每个箭头的起点、终点和正负号与描述一致。")),
    ("phasor", ("Phasor diagrams", "相量图"),
     ("Every arrow tip equals its complex value, and every stated sum closes.", "每个箭头的端点等于其复数值，每个声明的求和都闭合。")),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-Sketcher at " + RELEASE)
    args = ap.parse_args()
    cli = cli_at(args.cli, RELEASE)
    rec = dict(capability="aipe.sketch", release=RELEASE, commit=commit_of(args.checkout, RELEASE), kind="computed", script="tools/figures/" + SCRIPT)
    out = ROOT / "assets/project-figures/sketcher"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        run = lambda *a: subprocess.run([cli, *a], cwd=tmp, check=True, capture_output=True, text=True).stdout
        listed = [l.split()[:2] for l in run("examples", "--list").splitlines() if l.strip()]
        group = {n: ("converter" if k == "synthetic" else k) for n, k in listed}      # both are circuit schematics
        run("examples", "--all", "--ir-only", "-o", "ir")

        def draw(name, folder, *options):
            run("render", f"ir/{name}.json", "-o", folder, "--style", "light", *options)
            return json.loads((Path(tmp) / folder / f"{name}.report.json").read_text())

        with ThreadPoolExecutor(4) as pool:
            reports = dict(zip(group, pool.map(lambda n: draw(n, "out"), group)))
        bad = [n for n, r in reports.items() if r["status"] != "ok" or r["validation"]["status"] != "passed" or r["read_back"]["status"] != "passed"]
        if bad:
            sys.exit(f"examples that no longer pass their checks: {bad}")
        for name in (*SHOWN, THUMB):
            files = {}
            target = out / f"{name}.svg"
            shutil.copyfile(Path(tmp) / "out" / f"{name}.svg", target)
            command = f"aipe-sketcher examples {name} --ir-only -o ir; aipe-sketcher render ir/{name}.json -o out --style light"
            if name in SHOWN:
                draw(name, "narrow", "--width-px", str(NARROW_PX))         # exits non-zero when the tool refuses
                slim = out / f"{name}.narrow.svg"
                shutil.copyfile(Path(tmp) / "narrow" / f"{name}.svg", slim)
                files = dict(narrow_file=str(slim.relative_to(ROOT)), narrow_sha256=hashlib.sha256(slim.read_bytes()).hexdigest())
                command += f"; aipe-sketcher render ir/{name}.json -o narrow --style light --width-px {NARROW_PX}"
            write_record(f"pfig-sketcher-{name.replace('_', '-')}", **rec, command=command, file=str(target.relative_to(ROOT)),
                         sha256=hashlib.sha256(target.read_bytes()).hexdigest(), **files, origin=ORIGIN)

    count = {k: sum(g == k for g in group.values()) for k, *_ in KINDS}
    if sum(count.values()) != len(group):
        sys.exit(f"the tool lists a kind of example this page does not name: {sorted(set(group.values()))}")
    total = len(group)
    cells = "".join(f'\n    <div class="afig-blk"><b>{both(zh_name, en_name)} · {both(f"{count[k]} 个例子", f"{count[k]} examples")}</b><span>{both(zh_text, en_text)}</span></div>'
                    for k, (en_name, zh_name), (en_text, zh_text) in KINDS)
    write("pfig-sketcher-readback", head(SCRIPT, SOURCE) + '<figure class="afig">\n  <h3>'
          + both(f"{total} 个自带例子全部在本站画出并通过回读", f"All {total} built-in examples were drawn here and passed the read-back")
          + '</h3>\n  <div class="pj-kinds">' + cells + "\n  </div>\n  <figcaption>"
          + both(f"回读不证明设计正确。在本站运行 {SOURCE} 得到：<code>aipe-sketcher render</code>。",
                 f"The read-back does not prove the design right. Run here with {SOURCE}: <code>aipe-sketcher render</code>.") + "</figcaption>\n</figure>\n")
    write_record("pfig-sketcher-readback", **rec, command="aipe-sketcher examples --all --ir-only -o ir; aipe-sketcher render ir/<name>.json -o out --style light",
                 values={"kinds_of_drawing": len(KINDS), "examples": total, "examples_read_back": total - len(bad), "examples_by_kind": count})

    r = reports[SAMPLE]
    shown = {"diagram": r["diagram"], "description": {k: r["description"][k] for k in ("name", "buses", "elements", "devices")},
             "validation": {"status": r["validation"]["status"]}, "read_back": r["read_back"],
             "layout": {"acceptable": r["layout"]["acceptable"]}, "status": r["status"], "limitations": r["limitations"]}
    write("pfig-sketcher-sample", sample(SCRIPT, SOURCE, json.dumps(shown, indent=2)))
    write_record("pfig-sketcher-sample", **rec, command=f"aipe-sketcher render ir/{SAMPLE}.json -o out --style light")
    readme = " ".join((Path(args.checkout) / "README.md").read_text(encoding="utf-8").split())
    blocks = [{"host": "Claude Code", "commands": ["claude plugin marketplace add FulongLi/AIPE-Sketcher", "claude plugin install aipe-sketcher@aipe-sketcher"]},
              {"host": "Codex", "commands": ["codex plugin marketplace add FulongLi/AIPE-Sketcher", "codex plugin add aipe-sketcher@aipe-sketcher"]}]
    missing = [c for b in blocks for c in b["commands"] if f"`{c}`" not in readme]
    if missing:
        sys.exit(f"README no longer gives these commands: {missing}")
    write_record("pfig-sketcher-start", **{**rec, "kind": "released_output"}, source="README.md", values={"blocks": blocks})
    write("pthumb-sketcher", thumb_image(SCRIPT, SOURCE, f"assets/project-figures/sketcher/{THUMB}.svg", "schematic"))
    write_record("pthumb-sketcher", **rec, command=f"aipe-sketcher render ir/{THUMB}.json -o out --style light")


if __name__ == "__main__":
    main()
