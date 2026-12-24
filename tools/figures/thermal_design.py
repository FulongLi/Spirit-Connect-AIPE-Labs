#!/usr/bin/env python3
"""Figures of the AIPE Thermal Design project page, drawn from the released package.

Every value is the output of the `aipe-thermal` command line of the release named in RELEASE.
To regenerate after a pin move:

    python -m venv venv && venv/bin/pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@<tag>"
    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-Thermal-Design td
    python tools/figures/thermal_design.py --cli venv/bin/aipe-thermal --checkout td
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import curve, bars  # noqa: E402
from common import cli_at, commit_of, json_of, both, figure, sample, thumb_curve, write  # noqa: E402

RELEASE = "v0.3.2"
SCRIPT = "thermal_design.py"
SOURCE = "AIPE-Thermal-Design " + RELEASE
KIND = {"liquid": ("液冷板", "Liquid cold plate"), "forced": ("强迫风冷", "Forced air"), "natural": ("自然对流", "Natural convection")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-Thermal-Design at the release tag")
    args = ap.parse_args()
    cli = cli_at(args.cli, RELEASE)
    commit = commit_of(args.checkout, RELEASE)
    rec = dict(capability="aipe.thermal-design", release=RELEASE, commit=commit, kind="computed",
               script="tools/figures/" + SCRIPT)

    # The DAB case: three cooling concepts for the same devices.
    case = json_of(cli, ["dab-case"])
    options = case["cooling_summary"]["secondary"]
    rows_en = [(KIND[o["kind"]][1], o["tj_max_C"], f'{o["tj_max_C"]:.1f} °C') for o in options]
    rows_zh = [(KIND[o["kind"]][0], o["tj_max_C"], f'{o["tj_max_C"]:.1f} °C') for o in options]
    by = {o["kind"]: o for o in options}
    limit_ok = all(o["within_design_limit"] for o in options)
    aria_zh, aria_en = "三种散热方案下最高结温的横向条形图。", "Horizontal bars of the highest junction temperature with each of three cooling concepts."
    write("pfig-thermal-cooling", figure(
        SCRIPT, SOURCE,
        both(f"液冷和风冷的结温相差不到 {abs(by['forced']['tj_max_C'] - by['liquid']['tj_max_C']):.0f} °C，自然对流高出约 {by['natural']['tj_max_C'] - by['forced']['tj_max_C']:.0f} °C",
             f"Liquid and forced air are within {abs(by['forced']['tj_max_C'] - by['liquid']['tj_max_C']):.0f} °C of each other; natural convection runs about {by['natural']['tj_max_C'] - by['forced']['tj_max_C']:.0f} °C hotter"),
        both("副边桥器件的最高结温，单位 °C；10 kW 双有源桥算例，环境 40 °C", "Highest junction temperature of the secondary-bridge devices in °C; the 10 kW dual-active-bridge case, 40 °C ambient"),
        both(bars(rows_zh, aria_zh), bars(rows_en, aria_en)),
        both(("三种方案都在设计结温限值内。" if limit_ok else "") + f"解析模型结果，不是实测，也没有 CFD 或 FEM。器件损耗含占位数据（见下方“还做不到的”）。{SOURCE}，<code>dab-case</code>。",
             ("All three stay within the design junction limit. " if limit_ok else "") + f"Analytical model results: no measurement, no CFD or FEM. The device losses include placeholder data (see the limits below). {SOURCE}, <code>dab-case</code>.")))
    write_record("pfig-thermal-cooling", **rec, command="aipe-thermal dab-case", values={
        "converter_device_loss_W": round(case["loss_estimates"]["converter_total_W"], 1), "cooling_concepts": len(options),
        "tj_liquid_C": round(by["liquid"]["tj_max_C"], 1), "tj_forced_C": round(by["forced"]["tj_max_C"], 1),
        "tj_natural_C": round(by["natural"]["tj_max_C"], 1), "forced_sink_mass_kg": round(by["forced"]["mass_kg"], 3),
        "natural_sink_mass_kg": round(by["natural"]["mass_kg"], 3)})
    o = by["forced"]
    shown = {"cooling_summary": {"secondary": [{k: o[k] for k in ("option", "kind", "tj_max_C", "t_sink_C", "r_sink_to_fluid_K_per_W", "mass_kg", "within_design_limit")}]}}
    write("pfig-thermal-sample", sample(SCRIPT, SOURCE, json.dumps(shown, indent=2)))
    write_record("pfig-thermal-sample", **rec, command="aipe-thermal dab-case")

    # The Pareto front of a natural-convection plate-fin heat sink: thermal resistance against mass.
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "front.json"
        subprocess.run([cli, "heatsink-front", "--no-plot", "--json", str(out)], check=True, capture_output=True, text=True)
        front = json.loads(out.read_text())
    pts = sorted(((p["objectives"]["mass"] * 1e3, p["objectives"]["r_th"]) for p in front["points"]))
    mass, rth = [m for m, _ in pts], [r for _, r in pts]
    xmax = 50 * (int(max(mass) / 50) + 1)
    write("pfig-thermal-front", figure(
        SCRIPT, SOURCE,
        both(f"散热器越轻热阻越高：{len(pts)} 个最优设计从 {rth[-1]:.2f} 到 {rth[0]:.1f} K/W",
             f"A lighter heat sink costs thermal resistance: {len(pts)} optimal designs from {rth[-1]:.2f} to {rth[0]:.1f} K/W"),
        both(f"热阻（K/W）随质量（g）的变化；自然对流板翅散热器，{front['material']}，温升 40 K",
             f"Thermal resistance in K/W against mass in grams; natural-convection plate-fin sink, {front['material']}, 40 K rise"),
        curve(mass, [(rth, 1, "", False)], xmin=0, xmax=xmax, ymin=0, ymax=12, yticks=[0, 3, 6, 9, 12],
              xticks=[xmax * i // 5 for i in range(6)], xticks_narrow=[0, xmax // 2, xmax], xunit=" g", right=(20, 16),
              marks=[(mass[0], rth[0], both("最轻", "lightest"), "start")],
              aria=both(f"Pareto 前沿：质量从 {mass[0]:.0f} g 增加到 {mass[-1]:.0f} g 时，热阻从 {rth[0]:.1f} K/W 降到 {rth[-1]:.2f} K/W。",
                        f"The Pareto front: as mass grows from {mass[0]:.0f} g to {mass[-1]:.0f} g, thermal resistance falls from {rth[0]:.1f} to {rth[-1]:.2f} K/W.")),
        both(f"关联式模型的优化结果，不是实测；共评估 {front['n_evaluations']} 个设计，固定随机种子。{SOURCE}，<code>heatsink-front</code>（默认参数）。",
             f"Optimiser results on a correlation model, not measurements; {front['n_evaluations']} designs evaluated with a fixed seed. {SOURCE}, <code>heatsink-front</code> with its defaults.")))
    write_record("pfig-thermal-front", **rec, command="aipe-thermal heatsink-front --no-plot --json front.json", values={
        "points": len(pts), "evaluations": front["n_evaluations"], "material": front["material"],
        "lightest_g": round(mass[0], 1), "lightest_r_th_K_per_W": round(rth[0], 2),
        "heaviest_g": round(mass[-1], 1), "lowest_r_th_K_per_W": round(rth[-1], 3)})
    write("pthumb-thermal-design", thumb_curve(SCRIPT, SOURCE, mass, rth))
    write_record("pthumb-thermal-design", **rec, command="aipe-thermal heatsink-front --no-plot --json front.json")


if __name__ == "__main__":
    main()
