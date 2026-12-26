#!/usr/bin/env python3
"""Figures of the research topic "Soft-switching range of the 10 kW dual active bridge".

Every value is read from the result files of FulongLi/AIPE-Research at the commit named in COMMIT; nothing
is typed. Which rows and series to draw is stated in that repository, in
topics/002-dab-soft-switching-range/website/figures.md. Both figures put the boundary power on the vertical
axis, so a bridge is soft-switched above its line in both. To regenerate:

    git clone https://github.com/FulongLi/AIPE-Research research && git -C research checkout <COMMIT>
    python tools/figures/research_dab_soft_switching.py --checkout research
"""
import argparse, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from afig import curve  # noqa: E402
from common import both, commit_at, write  # noqa: E402
from research import REPOSITORY, frame, legend, record, rows_of  # noqa: E402

COMMIT = "789549f95cfda70af647eb206b89625a1473b581"
TOPIC = "topics/002-dab-soft-switching-range"
SCRIPT = "research_dab_soft_switching.py"
SOURCE = f"{REPOSITORY} at {COMMIT[:7]}"
RATED_KW = 10.0                                   # the top of the plane; a boundary of `inf` is drawn there
CRITERIA = [   # column, colour, Chinese, English, emphasised
    ("C_bridge1_W", 1, "C：死区时间内完成电荷转移（时域求解）", "C: charge moved within the dead time (solved in time)", True),
    ("A_bridge1_W", 2, "A：电流方向（设计工具所用）", "A: current direction (the tool's rule)", False),
    ("B1_bridge1_W", 3, "B1：电感能量对四倍 E<sub>oss</sub>", "B1: inductor energy against four times E<sub>oss</sub>", False),
    ("B2_bridge1_W", 4, "B2：电感能量对电荷做功", "B2: inductor energy against charge work", False)]
CAPTION = both("模型结果，已由一个独立编写的电路仿真在 36 个点上确认；不是测量。", "Model result, confirmed by an independent circuit simulation at 36 points; not a measurement. ")


def kw(text):
    """A boundary in kW; `inf` (not soft up to rated power) is drawn at the top of the plane."""
    value = float(text)
    return RATED_KW if math.isinf(value) else value / 1000


def origin(name):
    return both(f"数据取自 {REPOSITORY}（提交 {COMMIT[:7]}）的 <code>results/{name}</code>（CC BY 4.0）。",
                f" Drawn from <code>results/{name}</code> of {REPOSITORY} at commit {COMMIT[:7]} (CC BY 4.0).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkout", required=True, help="AIPE-Research at COMMIT")
    args = ap.parse_args()
    commit_at(args.checkout, COMMIT)

    # Figure 1: boundary power of the leading (800 V) bridge against port-2 voltage, for the four criteria.
    rows, digest = rows_of(args.checkout, TOPIC, "boundaries.csv")
    volts = [float(r["v2_V"]) for r in rows]
    if volts != sorted(volts) or len(volts) != 21:
        sys.exit("boundaries.csv no longer holds 21 rows in ascending port-2 voltage")
    lines = {col: [kw(r[col]) for r in rows] for col, *_ in CRITERIA}
    floor = min(min(v) for v in lines.values())                         # the lowest power of the plane
    at = lambda col, v: lines[col][volts.index(v)]
    solved, rule = at("C_bridge1_W", 400.0), at("A_bridge1_W", 400.0)
    if rule != floor:
        sys.exit("the current-direction rule no longer sits at the lowest power of the plane at 400 V")
    beyond = [f"{v:g}" for v, r in zip(volts, rows) if math.isinf(float(r["C_bridge1_W"]))]
    series = [(lines[col], colour, "", False, not strong) for col, colour, _, _, strong in CRITERIA]
    write("efig-dab-soft-switching-boundary", frame(
        SCRIPT, SOURCE,
        both(f"死区时间为 200 ns 时，超前桥只在一条线的上方才是软开关，这条线在 400 V 处达到 {solved:.1f} kW；电流方向判据在该处把这条线放在空载",
             f"With the 200 ns dead time the leading bridge is soft only above a line that reaches {solved:.1f} kW at 400 V; the current-direction rule puts the line at no load there"),
        both("800 V 桥失去零电压开通的边界功率（kW）随端口 2 电压（V）的变化，四种判据各一条线；每条线上方为软开关。功率由端口 1 流向端口 2，800 V，100 kHz，死区时间 200 ns",
             "Boundary power in kW below which the 800 V bridge loses zero-voltage switching, against port-2 voltage in V, one line per criterion; soft-switched above each line. Power flow port 1 to port 2, 800 V, 100 kHz, 200 ns dead time"),
        curve(volts, series, xmin=volts[0], xmax=volts[-1], ymin=0, ymax=RATED_KW, yticks=[0, 2.5, 5, 7.5, 10],
              xticks=[350, 375, 400, 425, 450], xticks_narrow=[350, 400, 450], xunit=" V", right=(46, 40),
              marks=[(400.0, solved, f"{solved:.1f} kW", "end", -10)],
              aria=both(f"时域求解的判据 C 给出的边界在 400 V 处为 {solved:.1f} kW，并随端口 2 电压升高而升高；电流方向判据在 400 V 处位于平面的最低功率 {floor:g} kW。",
                        f"The boundary of the solved criterion C is {solved:.1f} kW at 400 V and rises with port-2 voltage; the current-direction rule sits at the lowest power of the plane, {floor:g} kW, at 400 V."))
        + legend([(colour, zh, en, strong) for _, colour, zh, en, strong in CRITERIA]),
        both(f"端口 2 电压为 {'、'.join(beyond)} V 时，判据 C 的边界高于 {RATED_KW:g} kW：直到额定功率都不是软开关（画在图的上沿）。{floor:g} kW 是平面的最低功率：线落在该处表示一直到最低功率都是软开关。",
             f"At a port-2 voltage of {', '.join(beyond)} V the boundary of criterion C is above {RATED_KW:g} kW: not soft up to rated power (drawn at the top edge). {floor:g} kW is the lowest power of the plane: a line there means soft down to it."),
        CAPTION + origin("boundaries.csv")))
    record("efig-dab-soft-switching-boundary", COMMIT, SCRIPT, file=f"{TOPIC}/results/boundaries.csv", sha256=digest,
           rows="all 21 rows; columns A_bridge1_W, B1_bridge1_W, B2_bridge1_W, C_bridge1_W; inf drawn at 10 kW",
           values={"boundary_kW_at_400V": {col: round(at(col, 400.0), 4) for col, *_ in CRITERIA},
                   "lowest_power_of_plane_kW": floor, "criterion_C_not_soft_up_to_rated_power_at_V": beyond})

    # Figure 2: boundary power at 400 V against dead time; `baseline` is the reference design.
    rows, digest = rows_of(args.checkout, TOPIC, "sensitivities.csv")
    points = {}
    for r in rows:
        if r["name"] == "baseline":
            reference = 200.0                          # figures.md: `baseline` is 200 ns
            points[reference] = r
        elif r["name"].startswith("dead_time_ns=") and "_and_" not in r["name"]:
            points[float(r["name"].split("=")[1])] = r
    times = sorted(points)
    lead = [kw(points[t]["boundary1_400V_W"]) for t in times]
    lag = [kw(points[t]["boundary2_400V_W"]) for t in times]
    beyond = [f"{t:g}" for t in times if math.isinf(float(points[t]["boundary1_400V_W"]))]
    best = min(lead)
    t_best = times[lead.index(best)]
    ref = lead[times.index(reference)]
    write("efig-dab-soft-switching-dead-time", frame(
        SCRIPT, SOURCE,
        both(f"在 400 V，死区时间为 {t_best:g} ns 时超前桥到 {best:.1f} kW 仍是软开关，而 {reference:g} ns 时只到 {ref:.1f} kW",
             f"At 400 V the leading bridge stays soft down to {best:.1f} kW with a {t_best:g} ns dead time and only down to {ref:.1f} kW with {reference:g} ns"),
        both("端口 2 电压为 400 V 时失去零电压开通的边界功率（kW）随死区时间（ns）的变化；每条线上方为软开关。800 V，100 kHz，单移相",
             "Boundary power in kW below which zero-voltage switching is lost at a port-2 voltage of 400 V, against dead time in ns; soft-switched above each line. 800 V, 100 kHz, single phase shift"),
        curve(times, [(lead, 1, "", False), (lag, 2, "", False, True)], xmin=times[0], xmax=times[-1], ymin=0, ymax=RATED_KW,
              yticks=[0, 2.5, 5, 7.5, 10], xticks=[50, 100, 200, 300, 400], xticks_narrow=[50, 200, 400], xunit=" ns", right=(46, 40), points=True,
              marks=[(reference, ref, f"{reference:g} ns: {ref:.1f} kW", "start", 18)],
              aria=both(f"超前桥的边界功率在 {t_best:g} ns 时最低，为 {best:.1f} kW；参考设计的 {reference:g} ns 时为 {ref:.1f} kW；死区时间更长时继续升高。",
                        f"The boundary power of the leading bridge is lowest at {t_best:g} ns, {best:.1f} kW; it is {ref:.1f} kW at the reference design's {reference:g} ns and rises further with a longer dead time."))
        + legend([(1, "800 V 桥（超前桥）", "800 V bridge (leading)", True), (2, "400 V 桥（滞后桥）", "400 V bridge (lagging)", False)]),
        both(f"标出的点是参考设计的 {reference:g} ns。", f"The marked point is the reference design's {reference:g} ns. ") +
        both(f"死区时间为 {'、'.join(beyond)} ns 时，超前桥的边界高于 {RATED_KW:g} kW：直到额定功率都不是软开关（画在图的上沿）。",
             f"With a dead time of {', '.join(beyond)} ns the boundary of the leading bridge is above {RATED_KW:g} kW: not soft up to rated power (drawn at the top edge)."),
        CAPTION + both("灵敏度网格：端口 2 电压步长 10 V，给定移相角步长 0.5°。", "Sensitivity grid: port-2 voltage in 10 V steps, commanded phase shift in 0.5 degree steps.") + origin("sensitivities.csv")))
    record("efig-dab-soft-switching-dead-time", COMMIT, SCRIPT, file=f"{TOPIC}/results/sensitivities.csv", sha256=digest,
           rows="name == baseline (200 ns) or name starts with dead_time_ns= and has no _and_; boundary1_400V_W and boundary2_400V_W; inf drawn at 10 kW",
           values={"dead_time_ns": times, "leading_bridge_boundary_kW": [round(v, 4) for v in lead], "lagging_bridge_boundary_kW": [round(v, 4) for v in lag],
                   "leading_bridge_not_soft_up_to_rated_power_at_ns": beyond})


if __name__ == "__main__":
    main()
