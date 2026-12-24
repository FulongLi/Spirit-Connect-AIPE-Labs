#!/usr/bin/env python3
"""Figures of the AIPE Simulation Skills project page, from the release's own listing script.

    git clone --depth 1 --branch <tag> https://github.com/AIPE-Labs/AIPE-Simulation-Skills skills
    python tools/figures/simulation_skills.py --checkout skills
"""
import argparse, subprocess, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import bars  # noqa: E402
from common import commit_of, both, figure, sample, thumb_bars, write  # noqa: E402

RELEASE = "v0.3.1"
SCRIPT = "simulation_skills.py"
SOURCE = "AIPE-Simulation-Skills " + RELEASE
ACCESS = {"open_source": ("开源工具", "Open source"), "commercial": ("商业软件", "Commercial"), "free_proprietary": ("免费专有软件", "Free, proprietary"),
          "mixed": ("混合", "Mixed"), "target-dependent": ("取决于目标硬件", "Depends on the target")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkout", required=True, help="AIPE-Simulation-Skills at the release tag")
    co = ap.parse_args().checkout
    commit = commit_of(co, RELEASE)
    rec = dict(capability="aipe.simulation-skills", release=RELEASE, commit=commit, kind="computed", script="tools/figures/" + SCRIPT)
    run = lambda name: subprocess.run([sys.executable, f"scripts/{name}"], cwd=co, check=True, capture_output=True, text=True).stdout
    listing = run("list_skills.py")
    lines = listing.splitlines()
    rows = [l.split() for l in lines[2:] if l.startswith("pe-")]
    if not run("validate_skills.py").strip().startswith(f"Validated {len(rows)} skills"):
        sys.exit("validate_skills.py does not confirm the listed skills")
    counts = Counter(r[1] for r in rows)
    unknown = set(counts) - set(ACCESS)
    if unknown:
        sys.exit(f"access kinds without a label: {unknown}")
    order = sorted(counts, key=lambda k: -counts[k])
    with_alt = sum(1 for r in rows if r[-1].startswith("pe-") and r[-1] != r[0])
    zh = [(ACCESS[k][0], counts[k], str(counts[k])) for k in order]
    en = [(ACCESS[k][1], counts[k], str(counts[k])) for k in order]
    write("pfig-skills-access", figure(
        SCRIPT, SOURCE,
        both(f"{len(rows)} 个技能中有 {counts['open_source']} 个只用开源工具", f"{counts['open_source']} of the {len(rows)} skills use open-source tools only"),
        both("按所需软件的获取方式统计的技能数", "Number of skills by how the software they need is obtained"),
        both(bars(zh, "按软件获取方式统计的技能数的横向条形图。"), bars(en, "Horizontal bars of the number of skills by how their software is obtained.", 160)),
        both(f"{with_alt} 个技能指明了一个只用开源工具的替代技能。{SOURCE}，<code>scripts/list_skills.py</code>。",
             f"{with_alt} skills name an alternative skill that uses open-source tools only. {SOURCE}, <code>scripts/list_skills.py</code>.")))
    write_record("pfig-skills-access", **rec, command="python scripts/list_skills.py; python scripts/validate_skills.py", values={
        "skills": len(rows), "open_source": counts["open_source"], "commercial": counts["commercial"], "with_open_alternative": with_alt,
        "by_access": dict(counts)})
    write("pfig-skills-sample", sample(SCRIPT, SOURCE, "\n".join(lines[:2] + [l for l in lines[2:] if l.startswith("pe-")][:6] + ["..."])))
    write_record("pfig-skills-sample", **rec, command="python scripts/list_skills.py")
    write("pthumb-simulation-skills", thumb_bars(SCRIPT, SOURCE, [counts[k] for k in order]))
    write_record("pthumb-simulation-skills", **rec, command="python scripts/list_skills.py")


if __name__ == "__main__":
    main()
