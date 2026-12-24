#!/usr/bin/env python3
"""Figures and numbers of the DAB workflow project page, taken from the released AIPE-Workflows example.

Nothing is computed here. The script reads the Linux reference run that the release ships
(examples/dab-10kw/results-linux), its reproducibility report and its changelog, and
  * copies four figures the run itself produced, byte for byte, into assets/project-figures/dab/;
  * records the task list with gate and status, the gate statuses, the headline quantities and the three
    routed boards in _data/project_figures.yml, from where the page's includes draw them.

    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-Workflows wf
    python tools/figures/dab_workflow.py --checkout wf
"""
import argparse, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RELEASE = "v0.5.1"
RUN = "examples/dab-10kw/results-linux"
sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402

IMAGES = {
    "pfig-dab-level2-waveforms": "tasks/circuit-sim-level2/figure-overview.png",
    "pfig-dab-window-field": "tasks/fem-transformer-window/fem/leakage_level1/B_leakage.png",
    "pfig-dab-heatsink-temperature": "tasks/fem-heatsink/fem/h31.1347_level1/base_bottom_temperature.png",
    "pfig-dab-transformer-cad": "tasks/cad-transformer/cad/renders/dab_transformer.png",
}


def number(text):
    return float(text.replace("\u202f", "").replace(" ", "").replace("\u00a0", ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkout", required=True, help="AIPE-Workflows at the release tag")
    co = Path(ap.parse_args().checkout)
    git = lambda *a: subprocess.run(["git", "-C", str(co), *a], capture_output=True, text=True, check=True).stdout.strip()
    if git("describe", "--tags", "--exact-match") != RELEASE:
        sys.exit(f"{co} is not at {RELEASE}")
    commit = git("rev-parse", "HEAD")
    common = dict(capability="aipe.workflows", release=RELEASE, commit=commit, kind="released_output",
                  script="tools/figures/dab_workflow.py")
    run = co / RUN
    out = ROOT / "assets/project-figures/dab"
    out.mkdir(parents=True, exist_ok=True)
    for name, rel in IMAGES.items():
        target = out / (name.removeprefix("pfig-dab-") + ".png")
        shutil.copyfile(run / rel, target)
        write_record(name, **common, source=f"{RUN}/{rel}", file=str(target.relative_to(ROOT)),
                     sha256=hashlib.sha256(target.read_bytes()).hexdigest())

    workflow = json.loads((run / "workflow.json").read_text())
    status = {k: v["status"] for k, v in json.loads((run / "run.json").read_text())["tasks"].items()}
    verification = json.loads((run / "verification.json").read_text())
    tasks = [{"id": t["id"], "gate": t["gate"], "status": status[t["id"]], "long_running": bool(t.get("long_running"))}
             for t in workflow["tasks"]]
    gates = [{"id": g, "status": verification["gates"][g]["status"]} for g in verification["gate_order"]]
    write_record("pfig-dab-gates", **common, source=f"{RUN}/workflow.json, run.json, verification.json",
                 values={"tasks": tasks, "gates": gates,
                         "executed": sum(t["status"] == "completed" for t in tasks), "total": len(tasks)})

    report = (co / "docs/reproducibility.md").read_text(encoding="utf-8")
    def row(label):
        cells = [c.strip() for c in re.search(rf"^\| {re.escape(label)} \|(.*)$", report, flags=re.M)[1].split("|")]
        return cells[1]                                   # the Linux column
    transformer = [number(x) for x in row("Transformer core / copper / total loss").removesuffix(" W").split("/")]
    devices = [number(x) for x in row("Device loss per switch, primary / secondary").removesuffix(" W").split("/")]
    headline = {
        "level1_output_power_W": number(row("Level 1: output power").removesuffix(" W")),
        "level1_series_current_rms_A": number(row("Level 1: series current RMS").removesuffix(" A")),
        "level2_total_loss_W": number(row("Level 2: total loss").removesuffix(" W")),
        "transformer_total_loss_W": transformer[2],
        "device_loss_primary_W": devices[0], "device_loss_secondary_W": devices[1],
        "semiconductor_loss_W": number(row("Semiconductor loss, eight devices").removesuffix(" W")),
        "junction_temperature_C": number(row("Junction temperature, best cooling option").removesuffix(" °C")),
    }
    write_record("pfig-dab-headline", **common, source="docs/reproducibility.md, headline quantities, Linux column",
                 values=headline)

    changelog = (co / "CHANGELOG.md").read_text(encoding="utf-8")
    boards = []
    for m in re.finditer(r"^\| (primary-power|secondary-power|control)[^|]*\| `(\w+)` \| (\d+) of (\d+) \| (\d+) / (\d+) \| (\d+) / (\d+) [^|]*\| (\d+) \| `(\w+)` \| (\d+) min \|$", changelog, flags=re.M):
        g = m.groups()
        boards.append({"board": g[0], "outcome": g[1], "open": int(g[2]), "connections": int(g[3]),
                       "erc_errors": int(g[4]), "erc_warnings": int(g[5]), "drc_errors": int(g[6]),
                       "drc_warnings": int(g[7]), "router_stopped_by": g[9], "minutes": int(g[10])})
    if len(boards) != 3:
        sys.exit("the routed-board table of the changelog did not parse")
    write_record("pfig-dab-boards", **common, source="CHANGELOG.md, 0.5.1, the three routed boards", values={"boards": boards})
    print("wrote", len(IMAGES), "images and 3 records")


if __name__ == "__main__":
    main()
