#!/usr/bin/env python3
"""Figures of the AIPE Field Simulation project page, from the results recorded in the release.

Gmsh and Elmer are not run here. The curve and the bars are drawn from the summary files the release ships
(each named in its record with its SHA-256), two of its own result images are copied unchanged, and the
counts come from the release's `aipe-fieldsim self-test`, run here. To regenerate after a pin move:

    python -m venv venv && venv/bin/pip install "aipe-fieldsim @ git+https://github.com/AIPE-Labs/AIPE-Field-Simulation@<tag>"
    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-Field-Simulation fs
    python tools/figures/field_simulation.py --cli venv/bin/aipe-fieldsim --checkout fs
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import curve, bars  # noqa: E402
from common import cli_at, commit_of, text_of, both, figure, thumb_image, write, copy_image  # noqa: E402

RELEASE = "v0.3.0"
SCRIPT = "field_simulation.py"
SOURCE = "AIPE-Field-Simulation " + RELEASE
SWEEP = "examples/dab_10kw_heatsink/results/example_summary.json"
IMAGES = {"pfig-fieldsim-temperature": "examples/dab_10kw_heatsink/results/figures/2_temperature_3d.png",
          "pfig-fieldsim-leakage-field": "results/transformer/leakage_level2_B_leakage.png"}
ORIGIN = {"en": "Model result, not a measurement. Unchanged from the results recorded in " + SOURCE + "; click for full size.",
          "zh": "模型结果，不是实测。原样取自 " + SOURCE + " 中记录的结果；点击看原图。"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-Field-Simulation at the release tag")
    args = ap.parse_args()
    cli = cli_at(args.cli, RELEASE)
    co = Path(args.checkout)
    commit = commit_of(args.checkout, RELEASE)
    rec = dict(capability="aipe.field-simulation", release=RELEASE, commit=commit, script="tools/figures/" + SCRIPT)
    sha = lambda rel: hashlib.sha256((co / rel).read_bytes()).hexdigest()

    for name, rel in IMAGES.items():
        file, digest = copy_image(co, rel, f"assets/project-figures/field-simulation/{Path(rel).name}")
        write_record(name, **rec, kind="released_output", source=rel, file=file, sha256=digest, origin=ORIGIN)
    write("pthumb-field-simulation", thumb_image(SCRIPT, SOURCE, f"assets/project-figures/field-simulation/{Path(IMAGES['pfig-fieldsim-leakage-field']).name}", "field"))
    write_record("pthumb-field-simulation", **rec, kind="released_output", source=IMAGES["pfig-fieldsim-leakage-field"])

    # Junction temperature against the film coefficient, from the recorded heat-sink example.
    ex = json.loads((co / SWEEP).read_text())
    if ex["status"] != "executed" or not ex["all_checks_passed"]:
        sys.exit("the recorded heat-sink example is not an executed run with all checks passed")
    h = [p["h"] for p in ex["h_sweep"]]
    tj = [max(d["T_j_C"] for d in p["closure"].values()) for p in ex["h_sweep"]]
    design_h = ex["inputs"]["cooling"]["h_W_per_m2_K"]
    design_tj = tj[h.index(design_h)]
    prov = ex["provenance"]
    write("pfig-fieldsim-junction-h", figure(
        SCRIPT, SOURCE,
        both(f"换热系数从 {h[0]:g} 升到 {h[-1]:g} W/m²K，结温从 {tj[0]:.0f} °C 降到 {tj[-1]:.0f} °C",
             f"Raising the film coefficient from {h[0]:g} to {h[-1]:g} W/m²K takes the junction from {tj[0]:.0f} °C to {tj[-1]:.0f} °C"),
        both("结温（°C）随散热器表面换热系数（W/m²K）的变化；10 kW 双有源桥原边半桥散热器，环境 40 °C",
             "Junction temperature in °C against the film coefficient on the fins in W/m²K; heat sink of one primary half-bridge of the 10 kW dual active bridge, 40 °C ambient"),
        curve(h, [(tj, 1, "", False)], xmin=0, xmax=80, ymin=40, ymax=140, yticks=[40, 60, 80, 100, 120, 140],
              xticks=[0, 20, 40, 60, 80], xticks_narrow=[0, 40, 80], right=(20, 16), points=True,
              marks=[(design_h, design_tj, both(f"设计点 {design_tj:.1f} °C", f"design point, {design_tj:.1f} °C"), "start", -12)],
              aria=both(f"结温随换热系数升高而下降：{h[0]:g} W/m²K 时 {tj[0]:.0f} °C，设计点 {design_h:g} W/m²K 时 {design_tj:.1f} °C，{h[-1]:g} W/m²K 时 {tj[-1]:.0f} °C。",
                        f"The junction temperature falls as the film coefficient rises: {tj[0]:.0f} °C at {h[0]:g} W/m²K, {design_tj:.1f} °C at the design point of {design_h:g} W/m²K and {tj[-1]:.0f} °C at {h[-1]:g} W/m²K.")),
        both(f"有限元模型结果，不是实测；只求解了图中标出的 {len(h)} 个点，连线仅为便于阅读；换热系数是给定值，不是 CFD 算出的。取自 {SOURCE} 中记录的运行（Gmsh {prov['gmsh']}，Elmer {prov['elmersolver']}），本站未重新求解。",
             f"Finite-element model results, not measurements; only the {len(h)} marked points were solved and the line between them is a guide; the film coefficient is a supplied value, not computed by CFD. From the run recorded in {SOURCE} (Gmsh {prov['gmsh']}, Elmer {prov['elmersolver']}); not solved again here.")))
    write_record("pfig-fieldsim-junction-h", **rec, kind="released_output", source=SWEEP, source_sha256=sha(SWEEP), values={
        "design_h_W_per_m2K": design_h, "design_tj_C": round(design_tj, 1), "tj_at_lowest_h_C": round(tj[0], 1),
        "tj_at_highest_h_C": round(tj[-1], 1), "sweep_points": len(h)})

    # Leakage inductance: the finite-element value beside the one-dimensional estimate, two winding layouts.
    rows_en, rows_zh, vals = [], [], {}
    for key, en, zh in (("transformer", "Not interleaved", "不交错"), ("transformer_interleaved", "Interleaved", "交错")):
        rel = f"results/{key}/summary.json"
        r = json.loads((co / rel).read_text())["results"]
        fem, est = r["L_leakage_primary_H"]["value"] * 1e6, r["L_leakage_primary_1d_estimate_H"]["value"] * 1e6
        rows_en += [(f"{en} · 1-D", est, f"{est:.2f} µH"), (f"{en} · FEM", fem, f"{fem:.2f} µH")]
        rows_zh += [(f"{zh} · 一维估算", est, f"{est:.2f} µH"), (f"{zh} · 有限元", fem, f"{fem:.2f} µH")]
        vals[key] = {"fem_uH": round(fem, 3), "estimate_uH": round(est, 3), "difference_percent": round(100 * (est - fem) / est, 1),
                     "source": rel, "source_sha256": sha(rel)}
    worst = max(v["difference_percent"] for v in vals.values())
    write("pfig-fieldsim-leakage", figure(
        SCRIPT, SOURCE,
        both(f"有限元算出的漏感比一维估算低 {min(v['difference_percent'] for v in vals.values()):.1f}% 到 {worst:.1f}%",
             f"The finite-element leakage inductance is {min(v['difference_percent'] for v in vals.values()):.1f} to {worst:.1f} % below the one-dimensional estimate"),
        both("折算到原边的漏感，单位 µH；E 型磁芯变压器窗口，两种绕组排布", "Leakage inductance referred to the primary in µH; E-core transformer window, two winding layouts"),
        both(bars(rows_zh, "两种绕组排布下一维估算与有限元漏感的横向条形图。", 160), bars(rows_en, "Horizontal bars of the one-dimensional estimate and the finite-element leakage inductance for two winding layouts.", 160)),
        both(f"模型结果，不是实测；一维估算不计边缘磁通。取自 {SOURCE} 中记录的运行，本站未重新求解。",
             f"Model results, not measurements; the one-dimensional estimate ignores fringing. From the runs recorded in {SOURCE}; not solved again here.")))
    write_record("pfig-fieldsim-leakage", **rec, kind="released_output", source="results/transformer/summary.json, results/transformer_interleaved/summary.json", values={
        "leakage_fem_uH": vals["transformer"]["fem_uH"], "largest_difference_percent": worst, "layouts": vals})

    # Counts, from the self-test of the installed release and the release's index of recorded results.
    test = text_of(cli, ["self-test"])
    passed = re.search(r"(\d+) of (\d+) checks passed", test)
    if not passed or passed[1] != passed[2]:
        sys.exit("self-test did not pass every check")
    index = json.loads((co / "results/index.json").read_text())
    summaries = re.search(r"(\d+) recorded summaries present", test)
    write_record("pfig-fieldsim-facts", **rec, kind="computed", command="aipe-fieldsim self-test", source="results/index.json", values={
        "self_test_checks_passed": int(passed[1]), "recorded_runs": int(summaries[1]),
        "analytic_benchmarks": len(index["benchmarks"]), "models": len(index["models"])})


if __name__ == "__main__":
    main()
