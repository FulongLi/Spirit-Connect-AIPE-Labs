#!/usr/bin/env python3
"""Figures of the AIPE PCB Agent project page, from the example the release ships and its self-test.

KiCad is not run here. The board renders and the check results are those of the release's example
(examples/dab-10kw); the self-test of the installed release is run here and needs no KiCad.

    python -m venv venv && venv/bin/pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@<tag>"
    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-PCB-Agent pcb
    python tools/figures/pcb_agent.py --cli venv/bin/aipe-pcb --checkout pcb
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import bars  # noqa: E402
from common import cli_at, commit_of, both, figure, thumb_image, thumb_bars, write, copy_image  # noqa: E402

RELEASE = "v0.4.1"
SCRIPT = "pcb_agent.py"
SOURCE = "AIPE-PCB-Agent " + RELEASE
EX = "examples/dab-10kw"
BOARDS = {"primary-power": ("原边功率板", "Primary power"), "secondary-power": ("副边功率板", "Secondary power"), "control": ("控制板", "Control")}
ORIGIN = {"en": "A CAD render, not hardware: nothing was fabricated, energised or measured. Unchanged from the example of " + SOURCE + "; click for full size.",
          "zh": "CAD 渲染图，不是实物：没有制板，没有通电，也没有测量。原样取自 " + SOURCE + " 的算例；点击看原图。"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-PCB-Agent at the release tag")
    args = ap.parse_args()
    cli = cli_at(args.cli, RELEASE)
    co = Path(args.checkout)
    commit = commit_of(args.checkout, RELEASE)
    rec = dict(capability="aipe.pcb-agent", release=RELEASE, commit=commit, script="tools/figures/" + SCRIPT)

    for board in BOARDS:
        rel = f"{EX}/manufacturing/{board}/review/pcb_3d.png"
        file, digest = copy_image(co, rel, f"assets/project-figures/pcb-agent/{board}-3d.png")
        write_record(f"pfig-pcb-{board}", **rec, kind="released_output", source=rel, file=file, sha256=digest, origin=ORIGIN)
    write("pthumb-pcb-agent", thumb_image(SCRIPT, SOURCE, "assets/project-figures/pcb-agent/primary-power-3d.png", "board"))
    write_record("pthumb-pcb-agent", **rec, kind="released_output", source=f"{EX}/manufacturing/primary-power/review/pcb_3d.png")

    rows, sources = [], {}
    for board in BOARDS:
        rel = f"{EX}/verification/summary_{board}.json"
        s = json.loads((co / rel).read_text())
        drc = s["drc"]["finding_counts"]
        if drc["unconnected_items"] != s["routing"]["unresolved"]:
            sys.exit(f"{board}: DRC and router disagree on open connections")
        rows.append({"board": board, "erc_findings": s["erc"]["finding_count"], "open_connections": drc["unconnected_items"],
                     "drc_other_findings": drc["violations"], "drc_status": s["drc"]["status"], "tracks": s["routing"]["tracks"],
                     "vias": s["routing"]["vias"], "netlist_equal": s["netlist"]["passed"]})
        sources[rel] = hashlib.sha256((co / rel).read_bytes()).hexdigest()
        run_date = s["updated_utc"][:10]
    if any(r["drc_status"] != "failed" or r["erc_findings"] for r in rows):
        sys.exit("the example no longer has clean ERC and failed DRC on every board; rewrite the figure title")
    import yaml
    later = yaml.safe_load((Path(__file__).resolve().parents[2] / "_data/project_figures.yml").read_text(encoding="utf-8"))["pfig-dab-boards"]
    later_control = next(b["open"] for b in later["values"]["boards"] if b["board"] == "control")
    control = next(r["open_connections"] for r in rows if r["board"] == "control")
    zh = [(BOARDS[r["board"]][0], r["open_connections"], str(r["open_connections"])) for r in rows]
    en = [(BOARDS[r["board"]][1], r["open_connections"], str(r["open_connections"])) for r in rows]
    write("pfig-pcb-open", figure(
        SCRIPT, SOURCE,
        both("三块板都还有未连接项，所以没有一块通过 DRC", "Every board still has open connections, so none passes the design-rule check"),
        both("布线后仍未连接的连接数；该版本算例中的三块 10 kW 双有源桥电路板", "Connections still open after routing; the three boards of the release's 10 kW dual-active-bridge example"),
        both(bars(zh, "三块电路板布线后仍未连接的连接数的横向条形图。"), bars(en, "Horizontal bars of the connections still open on each of the three boards after routing.")),
        both(f"CAD 检查结果，不是实物。三块板的 ERC 均为 0 项；网表与电路板逐项一致。取自 {SOURCE} 算例中 {run_date} 的运行记录，本站未运行 KiCad。DAB 工作流页面报告的是同样三块板在之后一次有时间上限的持续集成运行中的结果，那次控制板有 {later_control} 条连接未布通（这里是 {control} 条）。",
             f"CAD check results, not hardware. ERC reports 0 findings on all three boards, and each board matches its netlist. From the run of {run_date} recorded in the example of {SOURCE}; KiCad was not run here. The DAB workflow page reports the same three boards from a later, time-limited continuous-integration run, in which the control board has {later_control} connections open (here {control}).")))
    write_record("pfig-pcb-open", **rec, kind="released_output", source=", ".join(sources), source_sha256=sources, values={
        "boards": len(rows), "rows": rows, "erc_findings_total": sum(r["erc_findings"] for r in rows),
        "open_connections_total": sum(r["open_connections"] for r in rows), "tracks_total": sum(r["tracks"] for r in rows),
        "vias_total": sum(r["vias"] for r in rows), "run_date": run_date, "control_open": control})

    # The older two-board example (5 kW SiC buck), for the "PCB Design" workflow card: router and DRC records.
    buck = "examples/sic-buck-400v-200v-5kw/verification"
    boards = {}
    for board in ("power", "control"):
        rel = f"{buck}/routing_progress_{board}.json"
        r = json.loads((co / rel).read_text())
        runs = [json.loads(p.read_text()) for p in sorted((co / buck / "drc").glob("*/run.json"))]
        drc = next(x for x in reversed(runs) if x["source_sha256"] == r["board_sha256"])       # the DRC run of this very board file
        boards[board] = {"tracks": r["tracks"], "vias": r["vias"], "open_connections": r["unresolved_count"],
                         "drc_findings": drc["finding_count"], "source": rel, "source_sha256": hashlib.sha256((co / rel).read_bytes()).hexdigest()}
    names = {"power": ("功率板", "Power board"), "control": ("控制板", "Control board")}
    b_zh = [(names[k][0], v["tracks"], str(v["tracks"])) for k, v in boards.items()]
    b_en = [(names[k][1], v["tracks"], str(v["tracks"])) for k, v in boards.items()]
    if any(v["open_connections"] or v["drc_findings"] for v in boards.values()):
        sys.exit("the SiC buck example no longer has 0 open connections and 0 DRC findings; rewrite its figure")
    write("pfig-pcb-buck", figure(
        SCRIPT, SOURCE,
        both("较早的 5 kW SiC Buck 示例：两块板都没有未布通的连接", "The older 5 kW SiC buck example: both boards have no connection left open"),
        both("每块板上布线的走线段数；两块板的 DRC 均为 0 项、未连接 0 项", "Tracks routed on each board; DRC reports 0 findings and 0 unconnected items on both"),
        both(bars(b_zh, "5 kW SiC Buck 示例两块电路板走线段数的横向条形图。"), bars(b_en, "Horizontal bars of the number of tracks on the two boards of the 5 kW SiC buck example.")),
        both(f"CAD 检查结果，不是实物：没有制板，也没有测试。该版本没有附带这两块板的渲染图，所以这里没有图片。取自 {SOURCE} 中该示例的布线和 DRC 记录，本站未运行 KiCad。",
             f"CAD check results, not hardware: not built and not tested. The release ships no render of these two boards, so there is no picture here. From the router and DRC records of that example in {SOURCE}; KiCad was not run here.")))
    write("pthumb-pcb-design-workflow", thumb_bars(SCRIPT, SOURCE, [b["tracks"] for b in boards.values()]))
    write_record("pthumb-pcb-design-workflow", **rec, kind="released_output", source=f"{buck}/routing_progress_<board>.json, {buck}/drc/*/run.json", values={
        "boards": len(boards), "open_connections_total": sum(b["open_connections"] for b in boards.values()),
        "drc_findings_total": sum(b["drc_findings"] for b in boards.values()), "by_board": boards})

    test = subprocess.run([cli, "self-test"], capture_output=True, text=True).stdout
    passed = re.search(r"PASS: (\d+) checks", test)
    if not passed:
        sys.exit("self-test did not pass")
    write_record("pfig-pcb-facts", **rec, kind="computed", command="aipe-pcb self-test", values={"self_test_checks_passed": int(passed[1])})


if __name__ == "__main__":
    main()
