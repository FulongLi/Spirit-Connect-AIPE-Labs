#!/usr/bin/env python3
"""Figures of the AIPE CAD Agent project page, from the release's own example and its self-test.

FreeCAD is not run here. The four renders are the release's example output, copied unchanged; the numbers
come from `aipe-cad self-test`, `template`, `resolve` and `materials`, which need no FreeCAD. To regenerate:

    python -m venv venv && venv/bin/pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@<tag>"
    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-CAD-Agent cad
    python tools/figures/cad_agent.py --cli venv/bin/aipe-cad --checkout cad
"""
import argparse, json, re, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from common import cli_at, commit_of, text_of, json_of, sample, thumb_image, write, copy_image  # noqa: E402

RELEASE = "v0.3.0"
SCRIPT = "cad_agent.py"
SOURCE = "AIPE-CAD-Agent " + RELEASE
RENDERS = {"pfig-cad-transformer": "dab_transformer.png", "pfig-cad-heatsink": "dab_heatsink.png",
           "pfig-cad-coldplate": "dab_coldplate.png", "pfig-cad-assembly": "dab_10kw_assembly.png"}
ORIGIN = {"en": "A CAD model, not hardware: illustrative geometry, not a manufacturable design. Unchanged from the example of " + SOURCE + "; click for full size.",
          "zh": "CAD 模型，不是实物：示意性几何，不是可制造的设计。原样取自 " + SOURCE + " 的算例；点击看原图。"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-CAD-Agent at the release tag")
    args = ap.parse_args()
    cli = cli_at(args.cli, RELEASE)
    commit = commit_of(args.checkout, RELEASE)
    rec = dict(capability="aipe.cad-agent", release=RELEASE, commit=commit, script="tools/figures/" + SCRIPT)

    for name, png in RENDERS.items():
        rel = f"examples/dab-10kw/renders/{png}"
        file, digest = copy_image(args.checkout, rel, f"assets/project-figures/cad-agent/{png}")
        write_record(name, **rec, kind="released_output", source=rel, file=file, sha256=digest, origin=ORIGIN)
    write("pthumb-cad-agent", thumb_image(SCRIPT, SOURCE, "assets/project-figures/cad-agent/dab_transformer.png", "cad"))
    write_record("pthumb-cad-agent", **rec, kind="released_output", source="examples/dab-10kw/renders/dab_transformer.png")

    test = subprocess.run([cli, "self-test"], capture_output=True, text=True).stdout
    passed = re.search(r"(\d+) of (\d+) checks passed", test)
    mass = re.search(r"transformer total mass \[kg\]: computed ([\d.]+)", test)
    if not passed or passed[1] != passed[2] or not mass:
        sys.exit("self-test did not pass every check")
    kinds = re.search(r"\{([a-z,]+)\}", text_of(cli, ["template", "--help"]))[1].split(",")
    materials = json_of(cli, ["materials"])
    with tempfile.TemporaryDirectory() as tmp:
        params = Path(tmp) / "transformer.json"
        params.write_text(text_of(cli, ["template", "transformer"]))
        resolved = json_of(cli, ["resolve", "transformer", str(params)])
    write_record("pfig-cad-facts", **rec, kind="computed", command="aipe-cad self-test; aipe-cad template --help; aipe-cad materials", values={
        "self_test_passed": int(passed[1]), "self_test_total": int(passed[2]), "component_kinds": len(kinds),
        "kinds": kinds, "materials": len(materials), "template_transformer_mass_kg": round(float(mass[1]), 3)})
    shown = {"kind": resolved["kind"], "name": resolved["name"],
             "core": {k: resolved["core"][k] for k in ("window_width", "centre_leg_area", "pair_volume", "mass")},
             "analytic_masses": resolved["analytic_masses"]}
    write("pfig-cad-sample", sample(SCRIPT, SOURCE, json.dumps(shown, indent=2)))
    write_record("pfig-cad-sample", **rec, kind="computed", command="aipe-cad template transformer > transformer.json; aipe-cad resolve transformer transformer.json")


if __name__ == "__main__":
    main()
