#!/usr/bin/env python3
"""Figures of the AIPE Magnetics Design project page, drawn from the released package.

Every value is the output of the `aipe-magnetics-design` command line of the release named in RELEASE.
To regenerate after a pin move:

    python -m venv venv && venv/bin/pip install "aipe-magnetics-design @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Design@<tag>"
    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-Magnetics-Design md
    python tools/figures/magnetics_design.py --cli venv/bin/aipe-magnetics-design --checkout md
"""
import argparse, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import curve, bars  # noqa: E402
from common import cli_at, commit_of, text_of, json_of, both, figure, sample, thumb_curve, thumb_bars, write  # noqa: E402

RELEASE = "v0.8.0"
SCRIPT = "magnetics_design.py"
SOURCE = "AIPE-Magnetics-Design " + RELEASE
FLUX_MT = list(range(50, 201, 10))     # the model's declared range; outside it the command refuses
LOSS = ["loss", "estimate", "N87", "--frequency", "100 kHz", "--temperature", "100 degC", "--json", "--flux"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-Magnetics-Design at the release tag")
    args = ap.parse_args()
    cli = cli_at(args.cli, RELEASE)
    commit = commit_of(args.checkout, RELEASE)
    rec = dict(capability="aipe.magnetics-design", release=RELEASE, commit=commit, kind="computed",
               script="tools/figures/" + SCRIPT)

    # Core loss density of N87 against peak flux density, one call per point.
    results = [json_of(cli, [*LOSS, f"{b} mT"]) for b in FLUX_MT]
    loss = [r["values"]["loss_density"]["quantity"]["value"] / 1e3 for r in results]     # kW/m^3
    model = results[0]["model"]["name"]
    at = dict(zip(FLUX_MT, loss))
    ratio = at[200] / at[100]
    top = 100 * (int(max(loss) / 100) + 1)
    command = 'aipe-magnetics-design loss estimate N87 --frequency "100 kHz" --temperature "100 degC" --flux "<50..200 step 10> mT" --json'
    write("pfig-magnetics-loss-flux", figure(
        SCRIPT, SOURCE,
        both(f"磁通密度加倍，N87 的磁芯损耗约为 {ratio:.1f} 倍", f"Doubling the flux density multiplies N87 core loss by about {ratio:.1f}"),
        both("磁芯损耗密度（kW/m³）随峰值磁通密度（mT）的变化；N87，100 kHz，100 °C，正弦励磁",
             "Core loss density in kW/m³ against peak flux density in mT; N87, 100 kHz, 100 °C, sinusoidal flux"),
        curve(FLUX_MT, [(loss, 1, "", False)], xmin=50, xmax=200, ymin=0, ymax=top,
              yticks=[top * i // 4 for i in range(5)], xticks=[50, 100, 150, 200], xticks_narrow=[50, 125, 200],
              xunit=" mT", right=(20, 16),
              marks=[(100, at[100], f"{at[100]:.0f} kW/m³", "start")],
              aria=both(f"N87 的磁芯损耗密度随峰值磁通密度上升：100 mT 时约 {at[100]:.0f} kW/m³，200 mT 时约 {at[200]:.0f} kW/m³。",
                        f"The core loss density of N87 rises with peak flux density: about {at[100]:.0f} kW/m³ at 100 mT and {at[200]:.0f} kW/m³ at 200 mT.")),
        both(f"模型估算，不是实测；所用模型：{model}。{SOURCE}，<code>loss estimate</code>，在模型声明的适用范围 50 到 200 mT 内每 10 mT 计算一次；范围之外该命令拒绝计算。",
             f"A model estimate, not a measurement; model: {model}. {SOURCE}, <code>loss estimate</code> evaluated every 10 mT over the model's declared range of 50 to 200 mT; outside it the command refuses.")))
    write_record("pfig-magnetics-loss-flux", **rec, command=command,
                 values={"loss_kW_per_m3_at_100mT": round(at[100], 2), "loss_kW_per_m3_at_200mT": round(at[200], 2), "model": model})
    write("pthumb-magnetics-design", thumb_curve(SCRIPT, SOURCE, FLUX_MT, loss))
    write_record("pthumb-magnetics-design", **rec, command=command)

    one = results[FLUX_MT.index(100)]
    shown = {"capability": one["capability"], "model": {k: one["model"][k] for k in ("id", "version")},
             "values": {"loss_density": {k: one["values"]["loss_density"][k] for k in ("quantity", "status")}},
             "verification": {k: one["verification"][k] for k in ("level", "state")}}
    write("pfig-magnetics-sample", sample(SCRIPT, SOURCE, json.dumps(shown, indent=2)))
    write_record("pfig-magnetics-sample", **rec, command=command.replace("<50..200 step 10>", "100"))

    # The bundled demonstration: the transformer of the 10 kW dual active bridge.
    demo = json_of(cli, ["demo", "dab-10kw", "--json"])
    step = next(s["result"] for s in demo["steps"] if s["result"]["capability"].endswith("design_transformer"))
    v = {k: q["quantity"]["value"] for k, q in step["values"].items()}
    cands = step["data"]["candidates"]
    ok = [c for c in cands if c["feasible"]]
    out = [c for c in cands if not c["feasible"]]
    best = min(ok, key=lambda c: c["total_loss_W"])
    rows = [(c["core_name"], c["total_loss_W"], f'{c["total_loss_W"]:.1f} W') for c in ok]
    write("pfig-magnetics-candidates", figure(
        SCRIPT, SOURCE,
        both(f"{len(ok)} 个可行磁芯中，{best['core_name']} 的损耗最低", f"Of the {len(ok)} feasible cores, {best['core_name']} loses least"),
        both("变压器总损耗估算（磁芯加铜损），单位 W；10 kW 双有源桥算例", "Estimated total transformer loss (core plus copper) in watts; the 10 kW dual-active-bridge demonstration"),
        bars(rows, both("各可行磁芯的变压器总损耗估算的横向条形图。", "Horizontal bars of the estimated total transformer loss of each feasible core.")),
        both(f"模型估算，不是实测。另有 {len(out)} 个候选磁芯被判为不可行：" + "；".join(c["core_name"] for c in out) + f"。{SOURCE}，<code>demo dab-10kw</code>。",
             f"Model estimates, not measurements. {len(out)} more candidates were judged not feasible: " + "; ".join(f'{c["core_name"]} ({c["reasons"][0].split(";")[0]})' for c in out) + f". {SOURCE}, <code>demo dab-10kw</code>.")))
    write_record("pfig-magnetics-candidates", **rec, command="aipe-magnetics-design demo dab-10kw --json", values={
        "selected_core": best["core_name"], "feasible": len(ok), "candidates": len(cands),
        "turns_primary": int(v["turns_primary"]), "turns_secondary": int(v["turns_secondary"]),
        "flux_density_peak_mT": round(v["flux_density_peak"] * 1e3, 1), "saturation_margin_percent": round(v["saturation_margin"] * 100, 1),
        "core_loss_W": round(v["core_loss"], 2), "copper_loss_W": round(v["copper_loss"], 2), "total_loss_W": round(v["total_loss"], 2)})

    write("pthumb-magnetics-design-workflow", thumb_bars(SCRIPT, SOURCE, [c["total_loss_W"] for c in ok]))
    write_record("pthumb-magnetics-design-workflow", **rec, command="aipe-magnetics-design demo dab-10kw --json")

    info = text_of(cli, ["info"])
    cat = re.search(r"catalogue: (\d+) materials, (\d+) cores, (\d+) manufacturers", info)
    ev = re.search(r"\((\d+) records, (\d+) capabilities\)", info)
    if not cat or not ev:
        sys.exit("`info` no longer prints the catalogue and evidence counts")
    write_record("pfig-magnetics-facts", **rec, command="aipe-magnetics-design info", values={
        "materials": int(cat[1]), "cores": int(cat[2]), "manufacturers": int(cat[3]),
        "evidence_records": int(ev[1]), "evidence_capabilities": int(ev[2])})


if __name__ == "__main__":
    main()
