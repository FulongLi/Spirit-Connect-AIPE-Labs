# AIPE Frontiers topic template

A Frontiers topic (an entry of the `explorations` collection) is an open research
question or investigation published at `/frontiers/<slug>/` (English) or
`/zh/frontiers/<slug>/` (Chinese). It
separates what is established from what is proposed, and states exactly what
evidence exists. Copy the template below into `_explorations/<slug>.md` or
`_explorations/zh/<slug>.md`, then run:

```sh
python tools/content_data.py --check
python -m unittest discover -s tests -v
```

The check fails when the status is not supported by the recorded evidence, when
a section is missing or out of order, or when a Hub artifact, domain or link does
not resolve. The shared vocabulary (statuses, evidence kinds, principles) is in
[`_data/explorations.yml`](../_data/explorations.yml).

## Rules

- **Do not invent results.** No simulation output, measurement or reference may
  appear unless it exists and is linked. "None yet" is a valid finding.
- **Separate established knowledge from the hypothesis.** "Existing knowledge"
  cites published work; everything else is labelled as proposal or result.
- **AI reasoning is not validation.** Record AI-assisted analysis as such, check
  every step, and verify every reference against its original source.
- **Simulation is not physical feasibility; human review is not experimental
  validation; neither is journal peer review.** The status labels say which.
- **Negative and inconclusive results are published.** Use `refuted` when the
  evidence contradicts the hypothesis, and keep the page.
- **One language per page.** A translation shares the file name and
  `translation_key`, lives in `_explorations/zh/`, and must carry the same status.
  Do not machine-translate an entry without review; an untranslated entry is
  simply absent from the other language's listing.

## Status and evidence

The status names the strongest evidence recorded so far. It is not a fixed
sequence: an entry can go from Concept straight to Refuted.

| Status | Requires in `evidence` |
| --- | --- |
| `concept` | nothing |
| `under-investigation` | at least one of `literature`, `ai-analysis`, `derivation` |
| `modelled` | a `model` item |
| `simulated` | a `simulation` item |
| `compared-with-open-data` | an `open-data-comparison` item |
| `human-reviewed` | a `human-review` item naming the `reviewer` |
| `experimentally-validated` | an `experiment` item |
| `refuted` | any evidence item |
| `closed-inconclusive` | any evidence item |

`model`, `simulation`, `open-data-comparison` and `experiment` items must `link` to
their files or data. An `open-data-comparison` item sets model or simulation results
against measurements that someone else published as open data; it must also name the
`dataset` (`name`, `source`, `licence`) and link to the script and result files. Its
status reads "Compared with open measurements": it is not an experiment of this
project, and the page must not word it as one.

Evidence must be open to the reader and must not change under the page. The check
requires every evidence link into GitHub to name a commit (40 characters), not a
branch. A separate step of the build job, `python tools/check_evidence_urls.py`
(it needs the network; run it by hand too before opening a pull request), requests
every external evidence link without credentials and fails on anything but success,
so a link into a private repository is refused. Publish the files first, then record
the evidence.

A topic ends in one of three ways: `experimentally-validated`, `refuted` (the evidence
contradicts the hypothesis) or `closed-inconclusive` (the work has stopped and the
evidence decides neither way). All three keep the page published.
Only entries with recorded evidence may set `featured: true`.

## The page form (`schema: 2`)

Every topic, a concept included, has one page form, so that topics are easy to look
through. The page shows, in this order: the title; "Introduction", with the question
as one line under it; "Result"; "Where
it stands" in three blocks (done and checked; still to do in software; to be
validated on hardware); the status with the evidence dots; the figures; "Limits"; the
hardware cards; the evidence record. The eight sections stay required and checked,
and are shown folded below as "Full record", with the references inside. The front
matter carries:

- **`intro`**: plain language, at most 600 characters: what the thing is, which
  problem this work addresses and for whom, for an engineer who is not a specialist
  in it. It comes before the result.
- **`finding`**: the result in one sentence (at most 200 characters). Only a topic
  with the status Concept may leave it out; its page then says "No result yet: this
  is an open question."
- **`done_items`**: 2 to 6 rows, each `text` (at most 140 characters: what is done)
  and `check` (at most 90: how it was checked, for example "recomputed by a separate
  checker with its own code", or "not checked independently"). A concept lists what
  exists (the question framed, the literature compared) with an honest `check`.
- **`open_software`**: 0 to 5 rows of at most 140 characters. While the software stage
  is open the block is headed "Still to do in software" and must not be empty. With
  `software_stage_complete: true` the topic's question is answered; the block is then
  headed "Next in software (beyond this topic's question)", may hold what would extend
  the work, and prints "Nothing planned." when empty.
- **`limits`**: two or three sentences (at most 400 characters): where the result
  stops holding.
- **`figures`** (optional): include files (`_includes/<name>.html`) in the shared
  figure style (`assets/figures.css`, reference sheet at `/style/figures/`). A figure
  is drawn by a script from the topic's published result files, never typed in; say in
  its caption what kind of result it is.
- **`hardware_stage`**: the hand-over to a laboratory, shown by the page under the
  heading "Hardware stage (to be validated)" (Chinese: 硬件阶段（待验证）); do not write
  that section in the body. Each row is one prediction of the software stage that a
  measurement can confirm or refute. A row has
  - `id` (`H1`, `H2`, …) and `prediction`, one sentence;
  - `quantity` and `operating_point`;
  - `predicted`: `value`, `low`, `high` (numbers, `low <= value <= high`), `unit` (an
    empty string for a ratio, which is then printed without a unit), and
    `dominated_by`, what dominates the width of the band;
  - `criterion`: `confirmed`, `refuted` and `inconclusive`, written now, before any
    measurement: confirmed inside the band, refuted outside it, inconclusive when the
    measurement uncertainty is wider than the band. The page shows it directly after
    the number: it is what makes the row a test;
  - `build`: what must be built or measured;
  - `measurement`: one sentence naming the method (for example two-winding B-H loop,
    calorimetry, drain-voltage waveform at the switching instant);
  - `instrument`: `class` and `requirement` (the accuracy or bandwidth needed).

  The check refuses a row without a number, an instrument and a criterion. So that the
  page cannot grow into a report, it also limits lengths in characters: `finding` 200;
  `prediction` 160; `quantity`, `operating_point`, `predicted.dominated_by`, `build`
  and `measurement` 140 each; `instrument.class` 120; `instrument.requirement` 160;
  each criterion sentence 100; at most three rows. The rest belongs in the full
  record or in the test plan: the optional top-level `hardware_stage_link`, a link
  into GitHub at a full commit, is shown under the cards as "Full test plan"
  (完整测试方案) and is checked like an evidence link. A topic
  whose rows are not defined yet sets `hardware_stage: []`, and the page says "To be
  defined when the software stage is complete."; a topic with nothing for hardware
  adds one sentence in `hardware_stage_note`.
- **`software_stage_complete: true`** (optional): allowed only when the topic records
  `model`, `simulation` or `open-data-comparison` evidence, its hardware stage is
  filled in (rows, or the note that nothing needs hardware). Pure software work can be finished and is then said to be finished; what is
  still open on hardware is listed.

On the index, a topic's card shows two plain chips under the title: "Software:
complete / in progress / not started" and "Hardware: n predictions open / not defined
yet / not needed / validated".

## Hub artifacts

`hub.uses` lists artifacts the investigation could use; `hub.produces` lists
artifacts it has produced. Both take IDs placed in `_data/hub.yml` (a Registry
ID such as `aipe.semiconductor-database`, a website ID such as
`site.llc-fha-gain`, or an Academy lab URL). Linking an artifact never changes
its maturity: a produced dataset or model is placed in the Hub with its own
status, through the normal Registry or `_data/hub.yml` review.

## Template

```markdown
---
title: "Short, specific title"
lang: en                                  # zh for _explorations/zh/
permalink: /frontiers/<slug>/             # /zh/frontiers/<slug>/ for zh
translation_key: <slug>                   # equals the file name
status: concept
question: "One-sentence research question, ending in a question mark?"
description: "One or two sentences for search results and social cards."
domains: [converters]                     # keys from _data/hub.yml domains
topics: [Power Electronics]               # optional card tags, in the entry's language
opened: 2026-10-08
updated: 2026-10-08
schema: 2
intro: "What the thing is, which problem this work addresses and for whom; plain language, at most 600 characters."
# finding: "The result in one sentence."  # required unless the status is concept
done_items:                               # 2 to 6 rows
  - text: "What is done (at most 140 characters)."
    check: "How it was checked, or: not checked independently (at most 90)."
  - text: "What is done."
    check: "How it was checked."
open_software:                            # 0 to 5 rows; not empty while the software stage is open
  - "What is still to do in software (at most 140 characters)."
limits: "Two or three sentences: where the result stops holding."
# figures: [pfig-<topic>-<name>.html]     # drawn by a script from the result files
featured: false
math: true                                # only if the page uses equations
ai_disclosure: "How AI was used to prepare this page, and what has (not) been reviewed."
evidence: []
# evidence:
#   - kind: simulation                    # see _data/explorations.yml evidence_kinds
#     summary: "What was done and what it showed, including its limits."
#     date: 2026-11-01
#     link: https://github.com/<owner>/<repo>/tree/<commit>/simulations
#   - kind: human-review
#     summary: "Checked the derivation in sections 2–3; open concerns recorded in issue #12."
#     reviewer: "Name, affiliation"
#     date: 2026-11-15
#   - kind: open-data-comparison
#     summary: "What was compared with what, over which conditions, and how large the difference is."
#     date: 2026-12-01
#     link: https://github.com/<owner>/<repo>/tree/<commit>/comparison
#     dataset: {name: "Data set name", source: "Who measured and published it", licence: "CC-BY-4.0"}
hardware_stage: []                        # rows as below; [] while they are not defined yet
# hardware_stage_note: "Nothing in this topic needs hardware: the question is about a data format."
# hardware_stage:
#   - id: H1
#     prediction: "One sentence a measurement can confirm or refute."
#     quantity: "Core loss of the transformer"
#     operating_point: "10 kW, 800 V to 400 V, 100 kHz, 100 °C"
#     predicted: {value: 21.5, low: 17.0, high: 26.0, unit: "W", dominated_by: "What dominates the band."}
#     build: "What must be built or measured."
#     measurement: "The method, in one sentence, for example calorimetry."
#     instrument: {class: "Instrument class", requirement: "Accuracy or bandwidth needed."}
#     criterion:
#       confirmed: "Measured value inside 17.0 to 26.0 W."
#       refuted: "Measured value outside 17.0 to 26.0 W."
#       inconclusive: "Measurement uncertainty wider than the band."
# hardware_stage_link: https://github.com/<owner>/<repo>/blob/<commit>/topics/<n>/HARDWARE-STAGE.md   # optional: "Full test plan"
# software_stage_complete: true           # only with model, simulation or open-data evidence and a filled hardware stage
hub:
  uses: []                                # Hub artifact IDs this work could use
  produces: []                            # Hub artifact IDs this work produced
learn:                                    # background reading in the same language
  - title: "Page title"
    url: /academy/...
    kind: "AIPE Academy"
---

## Research question

What question is being answered, why it matters and what it would make possible.

## Hypothesis

The proposal, why it might work, the physical principles and assumptions behind
it, and what result would falsify it.

## Existing knowledge

Established theory, technology and literature, with references. How the
proposal differs from existing approaches.

## AI-assisted investigation

The method: derivation, numerical analysis, modelling, simulation, literature
comparison or AI-assisted reasoning. State assumptions, software tools and model
limitations. Before any work is done, describe the planned method.

## Preliminary findings

Actual results only, with observations separated from interpretations. If there
are none, say so.

## Limitations and unknowns

Uncertainties, obstacles, assumptions that may be invalid and alternative
explanations.

## Human review and validation

What scientists and engineers need to review, and the experiments, measurements
or further simulations that could confirm or falsify the hypothesis.

## Open contributions

How others can take part, with links to repositories, datasets, simulation files
or discussions that exist.

### References

1. Authors, "Title," *Venue*, volume, year.
```

Headings for Chinese entries are 研究问题, 假设, 已有知识, AI 辅助研究, 初步发现,
局限与未知, 人工评审与验证 and 开放贡献.
