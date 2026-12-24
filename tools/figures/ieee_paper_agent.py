#!/usr/bin/env python3
"""Numbers and the output sample of the AIPE IEEE Paper Agent project page, from its own scripts run here.

The Registry pins no release, only a commit; the checkout must be at that commit. Nothing is drawn: the
tool produces text workspaces, so the page shows the real result of creating one.

    git clone https://github.com/FulongLi/AIPE-IEEE-Paper-Agent ieee && git -C ieee checkout <commit>
    python tools/figures/ieee_paper_agent.py --checkout ieee
"""
import argparse, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from common import commit_at, sample, thumb_number, write  # noqa: E402

COMMIT = "5192c621f4d1d53a40734aca62c0d180afc99194"
SCRIPT = "ieee_paper_agent.py"
SOURCE = "AIPE-IEEE-Paper-Agent at commit " + COMMIT[:7]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkout", required=True, help="AIPE-IEEE-Paper-Agent at the commit the Registry records")
    co = str(Path(ap.parse_args().checkout).resolve())
    commit_at(co, COMMIT)
    rec = dict(capability="aipe.ieee-paper-agent", release=None, commit=COMMIT, kind="computed", script="tools/figures/" + SCRIPT)
    py = lambda *a: subprocess.run([sys.executable, *a], cwd=co, capture_output=True, text=True)
    venues = py("scripts/create-manuscript.py", "--list-venues").stdout.split()
    with tempfile.TemporaryDirectory() as tmp:
        made = py("scripts/create-manuscript.py", "demo-paper", "--venue", "ieee-transactions", "--title", "Working Title", "--root", tmp)
        if made.returncode:
            sys.exit("create-manuscript.py failed: " + made.stderr[-400:])
        base = next(p for p in Path(tmp).rglob("main.tex")).parent
        files = sorted(str(p.relative_to(base)) for p in base.rglob("*") if p.is_file())
        check = py("scripts/check-latex.py", str(base))
        check_line = (check.stdout.strip().splitlines() or ["(no output)"])[-1].replace(str(base), "manuscripts/demo-paper").replace(tmp, "")
    top = sorted({f.split("/")[0] + ("/" if "/" in f else "") for f in files})
    text = ("$ python scripts/create-manuscript.py demo-paper --venue ieee-transactions --title \"Working Title\"\n"
            + "\n".join("  " + t for t in top) + f"\n$ python scripts/check-latex.py manuscripts/demo-paper\n  {check_line}  (exit code {check.returncode})")
    write("pfig-ieee-sample", sample(SCRIPT, SOURCE, text))
    write_record("pfig-ieee-sample", **rec, command="python scripts/create-manuscript.py demo-paper --venue ieee-transactions --title \"Working Title\"; python scripts/check-latex.py manuscripts/demo-paper")
    write_record("pfig-ieee-facts", **rec, command="python scripts/create-manuscript.py --list-venues; create-manuscript.py demo-paper --venue ieee-transactions", values={
        "venues": len(venues), "venue_ids": venues, "workspace_files": len(files), "check_latex_exit_code": check.returncode})
    for needed in ("AGENTS.md", "core/workflows/idea-to-paper.md"):      # the files the site's prompt sends an agent to
        if not (Path(co) / needed).is_file():
            sys.exit(f"{needed} is no longer in the repository; the prompt in _data/agents.yml names it")
    write_record("pfig-ieee-start", **{**rec, "kind": "released_output"}, source="AGENTS.md, core/workflows/idea-to-paper.md", values={"prompt_targets_exist": True})
    write("pthumb-ieee-paper-agent", thumb_number(SCRIPT, SOURCE, len(venues), "个 IEEE 期刊与会议模板", "IEEE venue templates"))
    write_record("pthumb-ieee-paper-agent", **rec, command="python scripts/create-manuscript.py --list-venues")


if __name__ == "__main__":
    main()
