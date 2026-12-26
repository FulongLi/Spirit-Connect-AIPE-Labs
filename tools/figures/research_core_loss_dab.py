#!/usr/bin/env python3
"""Figures of the research topic "Core loss under dual-active-bridge flux waveforms".

Every value is read from the result files of FulongLi/AIPE-Research at the commit named in COMMIT; nothing
is typed. Which rows, axes and series to draw is stated in that repository, in
topics/001-core-loss-under-dab-waveforms/website/figures.md. To regenerate:

    git clone https://github.com/FulongLi/AIPE-Research research && git -C research checkout <COMMIT>
    python tools/figures/research_core_loss_dab.py --checkout research
"""
import argparse, csv, hashlib, json, sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from afig import curve  # noqa: E402
from common import ROOT, both, commit_at, head, write  # noqa: E402

REPOSITORY = "FulongLi/AIPE-Research"
COMMIT = "c2d5ade41a191461d9f6c08958629497b7ff955f"
TOPIC = "topics/001-core-loss-under-dab-waveforms"
SCRIPT = "research_core_loss_dab.py"
SOURCE = f"{REPOSITORY} at {COMMIT[:7]}"
RECORD = ROOT / "_data" / "exploration_figures.yml"
RECORD_HEADER = ("# Data figures of research topic pages, written by the scripts in tools/figures/. Do not edit by hand.\n"
                 "# Each names the repository, commit and result file it was drawn from, with the file's SHA-256.\n")
DWELLS = ["0", "0.125", "0.2", "0.4"]            # the rows figures.md selects; 0 is the 50 % triangle
REASONS_ZH = {"rows do not bracket the point": "数据行没有包住该工作点", "0 rows in the window (< 8)": "窗口内 0 行（少于 8 行）"}
SOURCE_NOTE = both(
    "测量数据：Princeton MagNet（MIT 许可），N87 磁环，经 AIPE Magnetics Database 0.5.0 读取；第三方数据，未经 AIPE 核实。",
    "Measurements: Princeton MagNet (MIT licence), N87 toroid, read through AIPE Magnetics Database 0.5.0; third-party data, not verified by AIPE.")


def rows_of(checkout, name):
    path = Path(checkout) / TOPIC / "results" / name
    return list(csv.DictReader(path.open(encoding="utf-8"))), hashlib.sha256(path.read_bytes()).hexdigest()


def record(name, **fields):
    data = (yaml.safe_load(RECORD.read_text(encoding="utf-8")) if RECORD.exists() else {}) or {}
    data[name] = dict(repository=REPOSITORY, commit=COMMIT, script="tools/figures/" + SCRIPT, **fields)
    RECORD.write_text(RECORD_HEADER + yaml.safe_dump(dict(sorted(data.items())), sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")


def frame(title, sub, svg, note, caption):
    return (head(SCRIPT, SOURCE) + '<figure class="afig">\n  <h3>' + title + '</h3>\n  <p class="afig-sub">' + sub + "</p>\n  " + svg
            + ('\n  <p class="afig-note">' + note + "</p>" if note else "") + "\n  <figcaption>" + caption + "</figcaption>\n</figure>\n")


def only(values, what):
    if len(set(values)) != 1:
        sys.exit(f"{what} is not one value: {sorted(set(values))}")
    return values[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkout", required=True, help="AIPE-Research at COMMIT")
    args = ap.parse_args()
    commit_at(args.checkout, COMMIT)
    origin = f"{REPOSITORY}，提交 {COMMIT[:7]}", f"{REPOSITORY} at commit {COMMIT[:7]}"

    # Figure 1: error of the tool's model against core temperature at the design point, one line per dwell fraction.
    rows, digest = rows_of(args.checkout, "design_fixed_published.csv")
    sel = [r for r in rows if float(r["v2_V"]) == 400 and float(r["T_degC"]) <= 90 and r["measured_covered"] == "True" and r["dwell_fraction"] in DWELLS]
    temps = sorted({float(r["T_degC"]) for r in sel})
    flux = only([r["B_T"] for r in sel], "B_T of the selected rows")
    err = {d: [100 * float(next(r for r in sel if r["dwell_fraction"] == d and float(r["T_degC"]) == t)["e_tool"]) for t in temps] for d in DWELLS}
    ref = err["0"]
    lo, hi = min(min(v) for v in err.values()), max(max(v) for v in err.values())
    ymin, ymax = 10 * int(lo // 10), 10 * int(hi // 10 + 1)
    # The text of the page gives the median over the measured rows around the design point; name both.
    verdict_path = Path(args.checkout) / TOPIC / "results" / "heldout_verdicts.json"
    by_t = json.loads(verdict_path.read_text(encoding="utf-8"))["H1"]["by_temperature_degC"]
    median = [100 * by_t[f"{t:g}"]["median_e"] for t in (temps[0], temps[-1])]
    signed = lambda v: f"{v:+.0f}".replace("-", "\u2212")
    series = [(ref, 1, "", False)] + [(err[d], i + 2, "", False, True) for i, d in enumerate(DWELLS[1:])]
    legend = ('<p class="afig-legend"><span class="afig-swatch"><i class="afig-b1"></i><b>' + both("50 % 三角波（参考设计）", "50 % triangle (the reference design)") + "</b></span>"
              + "".join(f'<span class="afig-swatch"><i class="afig-b{i + 2}"></i>' + both(f"平顶占比 {d}", f"dwell fraction {d}") + "</span>" for i, d in enumerate(DWELLS[1:])) + "</p>")
    write("efig-core-loss-dab-temperature", frame(
        both("在设计工作点，磁芯冷时 iGSE 高估实测损耗，磁芯热时接近实测",
             "At the design point iGSE overestimates the measured loss when the core is cold and is close when it is hot"),
        both(f"设计工具的模型相对实测损耗的误差（%）随磁芯温度（°C）的变化；N87，100 kHz，{float(flux):.3f} T，无直流偏磁；每条线对应一个平顶占比",
             f"Error of the design tool's model against measured loss in % over core temperature in °C; N87, 100 kHz, {float(flux):.3f} T, zero DC bias; one line per dwell fraction"),
        curve(temps, series, xmin=temps[0], xmax=temps[-1], ymin=ymin, ymax=ymax, yticks=list(range(ymin, ymax + 1, 10)),
              xticks=temps, xticks_narrow=temps, xunit=" °C", right=(46, 40), points=True,
              aria=both(f"50 % 三角波（参考设计）下，模型误差从 {temps[0]:g} °C 时的 {signed(ref[0])} % 降到 {temps[-1]:g} °C 时的 {signed(ref[-1])} %；平顶占比越大，各温度下的误差越低。",
                        f"For the 50 % triangle (the reference design) the model's error falls from {signed(ref[0])} % at {temps[0]:g} °C to {signed(ref[-1])} % at {temps[-1]:g} °C; with more dwell the error is lower at every temperature.")) + legend,
        both(f"50 % 三角波是参考设计：在设计工作点本身，{temps[0]:g} °C 时 {signed(ref[0])} %，{temps[-1]:g} °C 时 {signed(ref[-1])} %（其周围实测数据行的中位数：{signed(median[0])} % 和 {signed(median[1])} %）。零线表示模型与实测一致。",
             f"The 50 % triangle is the reference design: {signed(ref[0])} % at {temps[0]:g} °C and {signed(ref[-1])} % at {temps[-1]:g} °C at the design point itself (median over the measured rows around it: {signed(median[0])} % and {signed(median[1])} %). The line at zero is agreement of model and measurement."),
        both("与公开测量数据（一只磁环）的对比，不是对变压器的测量。", "Comparison with open measurements (one toroid), not a measurement of the transformer. ")
        + SOURCE_NOTE + both(f"数据取自 {origin[0]} 的 <code>results/design_fixed_published.csv</code>（CC BY 4.0）。",
                             f" Drawn from <code>results/design_fixed_published.csv</code> of {origin[1]} (CC BY 4.0).")))
    record("efig-core-loss-dab-temperature", file=f"{TOPIC}/results/design_fixed_published.csv", sha256=digest,
           rows="v2_V == 400, T_degC <= 90, measured_covered true, dwell_fraction in 0, 0.125, 0.2, 0.4",
           also={"file": f"{TOPIC}/results/heldout_verdicts.json", "sha256": hashlib.sha256(verdict_path.read_bytes()).hexdigest(),
                 "values": {"median_error_percent_first_and_last_temperature": [round(v, 2) for v in median]}},
           values={"temperatures_degC": temps, "flux_density_T": float(flux),
                   "error_percent": {d: [round(v, 2) for v in err[d]] for d in DWELLS}})

    # Figure 2: measured loss with DC bias over the loss without, at the design point; the model's value is 1.
    rows, digest = rows_of(args.checkout, "design_bias_sensitivity.csv")
    covered = [r for r in rows if r["covered"] == "True"]
    field = only([r["H_dc_A_per_m"] for r in covered], "H_dc of the covered rows")
    temps = sorted(float(r["T_degC"]) for r in covered)
    ratio = [float(next(r for r in covered if float(r["T_degC"]) == t)["measured_ratio_to_zero_bias"]) for t in temps]
    missing = {}
    for r in rows:
        if r["covered"] != "True":
            missing.setdefault(r["H_dc_A_per_m"], set()).add(r["reason"])
    for h, reasons in missing.items():
        missing[h] = only(sorted(reasons), f"reason for {h} A/m")
        if missing[h] not in REASONS_ZH:
            sys.exit(f"no Chinese wording for the reason {missing[h]!r}")
    low, high = min(ratio), max(ratio)
    t_low, t_high = temps[ratio.index(low)], temps[ratio.index(high)]
    rise = lambda v: f"{100 * (v - 1):.0f}"
    write("efig-core-loss-dab-bias", frame(
        both(f"{field} A/m 的直流磁场使设计工作点的实测损耗升高 {rise(low)} % 到 {rise(high)} %",
             f"A DC field of {field} A/m raises the measured loss at the design point by {rise(low)} % to {rise(high)} %"),
        both(f"有 {field} A/m 直流偏磁时的实测磁芯损耗与无偏磁时之比，随磁芯温度（°C）的变化；N87，100 kHz，{float(flux):.3f} T，50 % 三角波",
             f"Measured core loss with {field} A/m of DC bias over the loss without, against core temperature in °C; N87, 100 kHz, {float(flux):.3f} T, 50 % triangle"),
        curve(temps, [(ratio, 1, "", False)], xmin=temps[0], xmax=temps[-1], ymin=0.9, ymax=1.3, yticks=[0.9, 1.0, 1.1, 1.2, 1.3],
              xticks=temps, xticks_narrow=temps, xunit=" °C", right=(46, 40), points=True,
              refs=[(1.0, both("模型：恒为 1", "model: 1 throughout"))],
              marks=[(t_high, high, f"{high:.2f}", "start", -12), (t_low, low, f"{low:.2f}", "end", 20)],
              aria=both(f"比值在 {t_high:g} °C 时最高，为 {high:.2f}；在 {t_low:g} °C 时最低，为 {low:.2f}；模型的值恒为 1。",
                        f"The ratio is highest at {t_high:g} °C, {high:.2f}, and lowest at {t_low:g} °C, {low:.2f}; the model's value is 1 throughout.")),
        both("设计磁通下没有数据覆盖：" + "；".join(f"{h} A/m（{REASONS_ZH[m]}）" for h, m in missing.items()) + "。",
             "Not covered at the design flux: " + "; ".join(f"{h} A/m ({m})" for h, m in missing.items()) + "."),
        both("与公开测量数据（一只磁环）的对比，不是对变压器的测量。", "Comparison with open measurements (one toroid), not a measurement of the transformer. ")
        + SOURCE_NOTE + both(f"数据取自 {origin[0]} 的 <code>results/design_bias_sensitivity.csv</code>（CC BY 4.0）。",
                             f" Drawn from <code>results/design_bias_sensitivity.csv</code> of {origin[1]} (CC BY 4.0).")))
    record("efig-core-loss-dab-bias", file=f"{TOPIC}/results/design_bias_sensitivity.csv", sha256=digest, rows="covered true",
           values={"dc_field_A_per_m": float(field), "temperatures_degC": temps, "ratio_to_zero_bias": [round(v, 4) for v in ratio],
                   "not_covered_A_per_m": {h: m for h, m in missing.items()}})


if __name__ == "__main__":
    main()
