---
layout: project
project: sketcher
title: "AIPE Sketcher — Schematics, Single-Line, Block and Phasor Diagrams"
permalink: /resources/ai-agent-team/aipe-sketch/
description: "Install AIPE Sketcher as a Codex or Claude Code plugin, and turn a description into an SVG schematic, single-line diagram, control block diagram or phasor diagram, read back and checked, with a JSON report."
role: Electrical drawings
intro: Turn a description into a schematic, single-line, control block or phasor diagram with AIPE Sketcher.
agent: sketch
start: install-codex
video_alt: "AIPE Sketcher Quick Start tutorial (99 seconds, captions, no sound): install the plugin, describe a circuit, get a schematic"
sections:
  - {id: overview, label: "Overview"}
  - {id: install-codex, label: "Install with Codex"}
  - {id: install-claude-code, label: "Install with Claude Code"}
  - {id: quick-start, label: "Generate your first schematic"}
  - {id: capabilities, label: "What it can do"}
  - {id: outputs, label: "Output files"}
  - {id: limits, label: "Before you use it"}
  - {id: licence, label: "Licence"}
---

## Describe it. Generate it. Validate it.
{: #overview }

**AIPE Sketcher turns a description into an SVG drawing and checks that the drawing is
faithful to it.** It draws circuit schematics, single-line diagrams, control block diagrams
and phasor diagrams. Describe what you want to Codex or Claude Code in plain English, or name
one of its examples; AIPE Sketcher places everything and reports what it checked.

It installs as a native plugin in Codex and Claude Code. Drawing and validation run locally
on your computer: it needs Python 3.9 or newer, and no API key, cloud service or extra
package installation.

The 99-second Quick Start video above shows the installation and a first schematic, with
version 0.2.0, which drew circuit schematics only. It has
captions and no sound. Its Codex and Claude Code windows are simplified reconstructions of
the apps, not screen recordings; the agent replies and the schematic come from a real run.

## Install with Codex
{: #install-codex }

In the Codex app (Codex in the ChatGPT desktop app works too):

1. Open Codex.
2. Go to **Plugins**.
3. Choose **Add a marketplace**, enter `FulongLi/AIPE-Sketcher` as the source and confirm
   with **Add marketplace**.
4. Select **AIPE Sketcher** in the list and click **Install**.
5. Start a new chat and describe the circuit you want.

Prefer the command line? Run these two commands, then restart Codex:

{% include agent-plugin-install.html agent='sketch' host='codex' lang='en' %}

## Install with Claude Code
{: #install-claude-code }

In a Claude Code session, enter these two commands one at a time:

{% include agent-plugin-install.html agent='sketch' host='claude' lang='en' %}

From a terminal, the same steps are `claude plugin marketplace add FulongLi/AIPE-Sketcher`
and `claude plugin install aipe-sketcher@aipe-sketcher`. Claude uses AIPE Sketcher
on its own when you ask for a schematic; you can also call it as `/aipe-sketcher:schematic`.

**Both apps need Python 3.9 or newer** (`python3` on macOS and Linux, `py -3` on Windows)
for the local drawing engine. Updating, removing and checking an installation are covered
in the repository's [plugin installation guide](https://github.com/FulongLi/AIPE-Sketcher/blob/main/docs/plugins.md).

## Generate your first schematic
{: #quick-start }

Once the plugin is installed, start a new chat and paste this request:

{% include agent-prompt.html agent='sketch' lang='en' id='aipe-sketcher-prompt' %}

The agent writes the circuit, draws it, checks it and replies with links to the SVG
schematic and its validation report, along with any assumptions it made. You can then
continue in plain language: “label the transformer turns ratio,” “add an output
inductor,” or “draw a synchronous buck converter instead.”

For your own circuit, include whatever you already know: the topology or purpose, the
components and important values, how they connect, the labels you want and an output
filename. For example:

> Using AIPE Sketcher, draw a buck converter with a 48 V input, a MOSFET, a diode, a 100 µH
> inductor, a 470 µF output capacitor and a 10 Ω load. Label the input and output, and ask
> me before assuming any connection I have not specified.

## What it can do
{: #capabilities }

- **Draw four kinds of diagram from a description** given in plain language through your AI
  agent: circuit schematics, single-line diagrams, control block diagrams, phasor diagrams.
- **Draw common power-electronics reference topologies** by name, including buck, boost,
  half and full bridge, dual active bridge, LLC resonant and three-phase inverter circuits.
- **Arrange everything automatically**: placement, routing and labels. A description says
  what is connected, never where it goes.
- **Check the drawing against the description**: it reads connections, signals and signs, or
  complex values back from the drawing and does not write one that differs.
- **Make an edition for a phone**, or refuse a drawing that would be too small to read there.
- **Export SVG drawings and JSON reports.**
- **Run locally** through Codex, Claude Code or the standalone Python command line.

## What files you get
{: #outputs }

- **SVG drawing (`.svg`):** open it in a browser or edit it in a vector tool such as
  Inkscape.
- **Report (`.report.json`):** validation, read-back, layout, and the limitations of that
  drawing.
- **Description (`.json`):** what was drawn, so the drawing can be revised and regenerated.

Developers can use the same engine without an agent through the `aipe-sketcher` command
line or the Python API; see the [command-line guide](https://github.com/FulongLi/AIPE-Sketcher/blob/main/docs/cli.md).
AIPE Sketcher does not export SPICE, simulation models or PCB files.

## Before you use the result
{: #limits }

The checks confirm that the drawing matches its description. They do not establish that the
design is right, component ratings, hardware safety or performance. Review component
orientation, values, labels, the assumptions in the report and every warning before using
the drawing in engineering work.

Complex or ambiguous circuits may need more detail in your request, and not every symbol
or layout is supported yet; unsupported cases are reported rather than drawn. Architecture,
known limits and test details are in the repository
[README](https://github.com/FulongLi/AIPE-Sketcher/blob/main/README.md).

## Licence
{: #licence }

AIPE Sketcher is **open source under the MIT License**. See the
[LICENSE](https://github.com/FulongLi/AIPE-Sketcher/blob/main/LICENSE). The bundled
electrical symbol sheet is separate third-party material released under CC0 1.0.
