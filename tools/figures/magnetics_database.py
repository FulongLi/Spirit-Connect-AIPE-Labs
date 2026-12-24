#!/usr/bin/env python3
"""Figures of the AIPE Magnetics Database page, from the released package and the data bundled with it.

The curve is one measurement table of the database, read with the release's own command line. It is shown
because its source licence permits it (the script refuses a table that is not under one of OPEN_LICENCES) and
the figure names the source and the licence.

    python -m venv venv && venv/bin/pip install "aipe-magnetics-database==<version>"
    git clone --depth 1 --branch v<version> https://github.com/AIPE-Labs/AIPE-Magnetics-Database mdb
    python tools/figures/magnetics_database.py --cli venv/bin/aipe-magnetics-db --checkout mdb
"""
import argparse, json, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from record import write_record  # noqa: E402
from afig import curve, bars  # noqa: E402
from common import cli_at, commit_of, text_of, json_of, both, figure, sample, thumb_curve, write  # noqa: E402

RELEASE = "v0.5.0"
SCRIPT = "magnetics_database.py"
SOURCE = "AIPE-Magnetics-Database " + RELEASE
TABLE = "measurement.princeton-magnet-n87-core-loss"
OPEN_LICENCES = {"MIT", "CC-BY-4.0", "CC0-1.0", "Apache-2.0"}
BANDS_KHZ = (50, 100, 200)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", required=True)
    ap.add_argument("--checkout", required=True, help="AIPE-Magnetics-Database at the release tag")
    args = ap.parse_args()
    cli = cli_at(args.cli, RELEASE)
    commit = commit_of(args.checkout, RELEASE)
    rec = dict(capability="aipe.magnetics-database", release=RELEASE, commit=commit, kind="computed", script="tools/figures/" + SCRIPT)

    info = json_of(cli, ["info"])
    canon = info["canonical"]
    licences = Counter()
    for line in text_of(cli, ["sources"]).splitlines():
        parts = [p for p in line.split("  ") if p.strip()]
        if len(parts) >= 3 and parts[1].strip() == "integrated":
            licences[parts[2].strip()] += 1
    order = sorted(licences, key=lambda k: (-licences[k], k))
    rows = [(k, licences[k], str(licences[k])) for k in order]
    n_sources = sum(licences.values())
    write("pfig-magdb-licences", figure(
        SCRIPT, SOURCE,
        both(f"{n_sources} 个已收录的数据来源各自保留自己的许可证", f"The {n_sources} integrated sources each keep their own licence"),
        both("按许可证统计的已收录数据来源数；许可证名称为数据库输出的原文", "Number of integrated data sources by licence, as the database names them"),
        bars(rows, both("按许可证统计的已收录数据来源数的横向条形图。", "Horizontal bars of the number of integrated data sources by licence."), 160),
        both(f"数据库不对任何数据重新授权。NOASSERTION 表示来源没有声明许可证。{SOURCE}，<code>aipe-magnetics-db sources</code>。",
             f"The database relicenses nothing. NOASSERTION means the source states no licence. {SOURCE}, <code>aipe-magnetics-db sources</code>.")))
    write_record("pfig-magdb-licences", **rec, command="aipe-magnetics-db info; aipe-magnetics-db sources", values={
        "materials": canon["canonical_materials"], "cores": sum(src["records"].get("core_geometry", 0) for src in info["sources"].values()), "measurement_tables": canon["measurement_records"],
        "table_rows": canon["table_rows_total"], "experimental_rows": canon["experimental_rows_independent"],
        "integrated_sources": n_sources, "by_licence": dict(licences)})

    prov = json_of(cli, ["provenance", TABLE])
    if prov["license"] not in OPEN_LICENCES:
        sys.exit(f"{TABLE} is under {prov['license']}; its values are not shown on the site")
    lab = next(e["reference"] for e in prov["evidence"] if e["kind"] == "measurement")
    table = json_of(cli, ["measurements", "table", TABLE, "--waveform", "sinusoidal", "--temperature", "25 degC", "--limit", "200000", "--json"])
    cols = [c["name"] for c in table["columns"]]
    f_i, b_i, h_i, p_i = (cols.index(n) for n in ("frequency", "flux_density_peak", "dc_bias_field", "loss_density"))
    series, shown = [], {}
    for colour, khz in enumerate(BANDS_KHZ, 1):
        pts = sorted((r[b_i] * 1e3, r[p_i] / 1e3) for r in table["rows"] if round(r[f_i] / 1e3) == khz and r[h_i] == 0)
        if len(pts) < 8:
            sys.exit(f"fewer than 8 measured points near {khz} kHz")
        series.append((khz, colour, pts))
        shown[f"points_{khz}kHz"] = len(pts)
    xmax = 50 * (int(max(p[0] for _, _, pts in series for p in pts) / 50) + 1)
    ymax = max(p[1] for _, _, pts in series for p in pts)
    step = 10 ** (len(str(int(ymax))) - 1)
    ymax = step * (int(ymax / step) + 1)
    svgs = []
    # one curve per frequency: the points of each are joined in order of flux density
    from afig import GEOM, fmt
    for kind, g in GEOM.items():
        g = dict(g); g["right"] = 62 if kind != "w300" else 54
        x0, x1, y0, y1 = g["left"] + 6, g["w"] - g["right"], g["top"], g["h"] - g["bottom"]
        fx = lambda v: x0 + (x1 - x0) * v / xmax
        fy = lambda v: y1 - (y1 - y0) * v / ymax
        aria = both("N87 在 25 °C、正弦励磁下实测的磁芯损耗密度随峰值磁通密度的变化，50、100 和 200 kHz 三条曲线，频率越高损耗越大。",
                    "Measured core loss density of N87 at 25 °C under sinusoidal excitation against peak flux density, three curves at 50, 100 and 200 kHz; the higher the frequency, the higher the loss.")
        p = [f'<svg class="afig-{kind}" viewBox="0 0 {g["w"]} {g["h"]}" role="img" aria-label="{aria}">']
        for i in range(5):
            t = ymax * i / 4
            p.append(f'<line class="{"afig-zero" if i == 0 else "afig-grid"}" x1="{x0}" y1="{fy(t):.1f}" x2="{x1}" y2="{fy(t):.1f}"/>')
            p.append(f'<text class="afig-tk" x="{x0-8}" y="{fy(t)+4:.1f}" text-anchor="end">{fmt(t)}</text>')
        ticks = [0, xmax / 2, xmax] if kind == "w300" else [xmax * i / 5 for i in range(6)]
        for i, t in enumerate(ticks):
            p.append(f'<text class="afig-tk" x="{fx(t):.1f}" y="{g["h"]-8}" text-anchor="middle">{fmt(t)}{" mT" if i == len(ticks) - 1 else ""}</text>')
        last = -99
        for khz, colour, pts in series:
            p.append(f'<path class="afig-line afig-s{colour}" d="M' + " L".join(f"{fx(x):.1f},{fy(y):.1f}" for x, y in pts) + '"/>')
            p.extend(f'<circle class="afig-f{colour}" cx="{fx(x):.1f}" cy="{fy(y):.1f}" r="2"/>' for x, y in pts)
        for khz, colour, pts in sorted(series, key=lambda s: fy(s[2][-1][1])):
            y = max(fy(pts[-1][1]), last + 15); last = y
            p.append(f'<text class="afig-dl" x="{fx(pts[-1][0])+9:.1f}" y="{y+4:.1f}">{khz} kHz</text>')
        p.append("</svg>")
        svgs.append("".join(p))
    total = sum(len(pts) for _, _, pts in series)
    write("pfig-magdb-n87-loss", figure(
        SCRIPT, SOURCE,
        both("数据库里的一张实测表：N87 的磁芯损耗随磁通密度和频率上升", "One measured table of the database: N87 core loss rises with flux density and with frequency"),
        both("磁芯损耗密度（kW/m³）随峰值磁通密度（mT）的变化；N87，25 °C，正弦励磁，无直流偏置", "Core loss density in kW/m³ against peak flux density in mT; N87, 25 °C, sinusoidal excitation, no DC bias"),
        "\n  ".join(svgs),
        both(f"实测数据，图中每个点是一次测量（共 {total} 个点）。测量者：{lab}；许可证 {prov['license']}。数值按来源原样给出，未经 AIPE 核实。{SOURCE}，<code>measurements table</code>。",
             f"Measured data; every dot is one measurement ({total} in all). Measured by {lab}; licence {prov['license']}. Values are as the source published them and are not verified by AIPE. {SOURCE}, <code>measurements table</code>.")))
    write_record("pfig-magdb-n87-loss", **rec, command=f'aipe-magnetics-db measurements table {TABLE} --waveform sinusoidal --temperature "25 degC" --limit 200000 --json',
                 values={"table": TABLE, "licence": prov["license"], "measured_by": lab, "rows_in_table": table["total_rows"], "rows_selected": table["returned_rows"], **shown})
    mid = series[1][2]
    write("pthumb-magnetics-database", thumb_curve(SCRIPT, SOURCE, [x for x, _ in mid], [y for _, y in mid]))
    write_record("pthumb-magnetics-database", **rec, command="aipe-magnetics-db measurements table " + TABLE)
    found = text_of(cli, ["measurements", "find", "--material", "TDK N87", "--quantity", "core_loss", "-f", "100 kHz", "-t", "90 degC"])
    write("pfig-magdb-sample", sample(SCRIPT, SOURCE, found.rstrip()))
    write_record("pfig-magdb-sample", **rec, command='aipe-magnetics-db measurements find --material "TDK N87" --quantity core_loss -f "100 kHz" -t "90 degC"')


if __name__ == "__main__":
    main()
