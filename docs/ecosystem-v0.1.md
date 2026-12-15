# AIPE presentation integration

AIPE means **AI for Power Engineering**. This website presents capabilities and
education maintained in other repositories. Registry owns capability discovery;
Academy owns canonical teaching material. This repository still owns branding,
navigation, SEO and editorial RESEARCH/BUILD/NEWS content.

## Reproducible synchronization

```sh
python -m pip install -r requirements-dev.txt
python tools/sync_ecosystem.py --registry ../AIPE-Registry --academy ../AIPE-Academy
python tools/hub_data.py --write
python tools/sync_ecosystem.py --check
python tools/hub_data.py --check
python -m unittest discover -s tests -v
bundle exec jekyll build --strict_front_matter
python tools/check_public_build.py _site
python tools/check_site_links.py _site
```

### Registry pin and the task-first index

`_data/registry_pin.yml` names the one AIPE-Registry release the site is built from (repository, tag, commit).
The sync refuses a Registry checkout that is not exactly that commit, carrying that tag, unmodified. Moving
the pin is a one-line change and a rebuild:

```sh
# 1. edit the tag and commit in _data/registry_pin.yml
git -C ../AIPE-Registry fetch --tags && git -C ../AIPE-Registry checkout <tag>
python tools/sync_ecosystem.py --registry ../AIPE-Registry --academy ../AIPE-Academy   # Academy at its pinned revision
python tools/hub_data.py --write && python tools/hub_data.py --check
```

From Registry 0.3 the sync also serves, byte for byte, `generated/llms.txt` as `/llms.txt`, the capability
cards as `/capabilities/<id>.md` and `graduation.json`, so every relative link inside `llms.txt` resolves on
the site. `_data/registry_start.json` holds the "Find by task" and "How to start" tables of `llms.txt` as
data; `/start/` and `/zh/start/` (`_includes/registry-start.html`) render it and state the Registry release
and the date of the "verified" marks. Nothing is added on the site: a capability that has not declared a
start is shown with the Registry's own `missing: …` mark. A layout of `llms.txt` the parser does not know
fails the sync. The home page links `/start/` for people and `/llms.txt` for agents;
`tools/check_public_build.py` checks the served bytes, the links and both rendered pages.

### Community request list

`/community/` and `/zh/community/` ("Tell us what you need") show the curated list of community requests. The
list is `generated/requests.json` of [AIPE-Labs/AIPE-Community](https://github.com/AIPE-Labs/AIPE-Community),
format `aipe.community/requests/1`, pinned at the commit named in `_data/community_pin.yml` (that repository
has no tags). The site never reads or shows raw posts; an entry links to its post.

```sh
# 1. edit the commit in _data/community_pin.yml
git -C ../AIPE-Community fetch && git -C ../AIPE-Community checkout <commit>
python tools/sync_community.py --community ../AIPE-Community
python tools/sync_community.py --check
```

The sync refuses a checkout that is not exactly the pinned commit, unmodified, and a file whose shape it does
not know. It writes the same bytes to `community/requests.json` (served at `/community/requests.json` for
programs and agents) and `_data/community_requests.json` (read by `_includes/community-page.html`), and
records the SHA-256 in `_data/community_lock.json`. Nothing refreshes the pin automatically.
`tools/check_public_build.py` checks the served bytes and both pages; `tools/check_community_fixture.py`
builds a copy of the site with `tests/fixtures/community-requests.json` to check the non-empty rendering,
and the fixture is never deployed. The page's wording about what to post, what happens to a post and what not
to post follows the README of AIPE-Community.

Before refresh, validate the Registry and Academy source checkouts and commit
their changes. The synchronizer reads generated Registry JSON/Markdown and the
Academy catalogue, verifies lesson hashes/references, converts relative links,
and copies teaching assets. It rejects source Liquid and path escapes before
writing. Only generated presentation artifacts are copied; no external code is
executed. Text uses canonical UTF-8/LF for Windows/Linux reproducibility.
CI uses Ruby 3.3 and Bundler 2.6.9; the legacy Bundler 1.17 lock metadata was
incompatible with Ruby 3.3. Existing gem dependency versions remain pinned.

`_data/ecosystem-lock.json` records canonical source identities, actual checkout
repositories, immutable commits, input hashes and every generated artifact hash.
CI checks out Academy at that exact reviewed revision and regenerates its pages
before Jekyll. Registry output is consumed as a hash-locked data snapshot. Updates
to either source require an explicit refresh and reviewable PR; builds never
follow an unpinned `main` or silently rewrite another repository. Contributors
can validate and build the committed presentation offline after dependencies are
installed. A source checkout in a fork is recorded as such until its PR is merged.

Public endpoints are `/aipe.json` and `/aipe.md` (raw generated files), and
`/academy/<domain>/<slug>/`. Folder changes in Academy do not change lesson URLs.
Retiring a generated URL requires a reviewed redirect; synchronization refuses
to silently delete it. The Academy index shows whether each item is an outline,
draft or available lesson. Public readers do not need to open GitHub for lessons.
Supporting curriculum-research documents may link to their canonical repository.
The former manually curated index is preserved unchanged as
[the historical v0 resource index](../legacy/aipe-resource-index-v0.md), so useful
legacy hardware/reference links remain accessible without polluting Registry's
canonical capability set. Its original terminology describes that older snapshot.

## Academy v0.2 integration

AIPE Academy v0.2 publishes three generated files per pinned revision, and the
synchronizer consumes all of them:

| Academy output | Website artifact | Role |
| --- | --- | --- |
| `generated/lessons.json` (schema 0.2.0; 0.1.0 still accepted) | `academy/<slug>.md` | Lesson pages. New front matter: `domain`, `track`, `module`, `covers`, `concept`, `translations`, `translation_status`, `lesson_format`, `labs`, `lab_urls`, `academic_references`, `canonical_source_url`, `source_revision`. |
| `generated/knowledge-graph.json` | `_data/knowledge_graph.yml` (generated) and `_data/academy_graph.json` (verbatim) | Topics of the interactive knowledge graph are the Academy's modules; subjects are its four domain ids; `requires`, `related`, lesson attachments and coverage `status` come from the Academy. The website adds only its own links per topic in `_data/knowledge_graph_resources.yml`. |
| `generated/academic-references.json` | `_data/academic_references.json` (verbatim) | MIT OpenCourseWare reference baseline: verified title, term, level, verification date and official URL per course, with the lessons that cite it. |

The four canonical domains are `foundations`, `power-electronics`,
`power-systems` and `renewable-energy`; the former `renewables` subject key and
its URLs `/academy/renewables/` and `/zh/academy/renewables/` redirect to
`/academy/renewable-energy/` and `/zh/academy/renewable-energy/` (`legacy/`).
Academy stages in `_data/academy.yml` are the domains; learning stages and
paths (the seven-stage power-electronics path with its G1/G2/G3 gates) are a
separate dimension published inside `_data/academy_graph.json`.

Each lesson page now ends with two site-rendered panels: **Lesson resources**
(knowledge module, canonical Markdown source on GitHub with the pinned
revision, lab scripts, translation availability and the AIPE Academy
installation link) and **Academic references**, labelled external, listing the
cited MIT OCW courses from the synced data with the non-affiliation statement.
The lesson body keeps its own Academic References section as canonical
content. Language switching on a lesson leads to its recorded translation when
the Academy catalogue has one (same `concept`), otherwise to the other
language's Academy entry point; `hreflang` alternates are emitted only for real
translation pairs.

`tools/hub_data.py --check` additionally verifies that every topic in the
resource overlay exists in the generated graph and that every reference id a
lesson cites exists in the synced reference data; `tools/check_public_build.py`
verifies the four subject pages in both languages, the `renewables` redirects,
the canonical source link and the academic references panel on every lesson
that cites a reference. The `/plugin/` page describes how to install the
Academy as a Codex skill or Claude Code plugin from its repository.

## Hub presentation data

The public site is organised as an **AIPE Hub** (artifact dimension: Data &
Models, Tools & Agents, Workflows; reference designs and Academy labs are both
Workflows, and each card keeps its own type) and **Engineering** domains (Devices,
Magnetics, Converters, Control, Energy Storage, Microgrids, Energy Systems).
Both views, the homepage feed, the Academy subject pages and knowledge graph,
the Plugin page agent cards and the client-side search index are rendered from these data files:

| File | Owner | Role |
| --- | --- | --- |
| `_data/registry.json` | derived | Byte-identical mirror of `/aipe.json`. GitHub Pages cannot read a root file from Liquid, so `tools/hub_data.py --write` copies it after every Registry sync. Never edit it by hand. |
| `_data/hub.yml` | this site | Placement only: Hub category, engineering domains, featured order and on-site pages for each artifact. Registry artifacts carry no restated metadata; only website-owned artifacts (`id: site.*`) describe themselves. |
| `_data/academy.yml` | this site | The four Academy subjects (stages): labels, subject page URL, colour, generated lesson URLs, practical examples and resources, in both languages. Lesson titles, language, status and durations come from the generated pages. |
| `_data/knowledge_graph.yml` | this site | The engineering knowledge graph: topics per subject, subtopics, prerequisites, related topics, lesson URLs and supporting pages, with English and Chinese labels. Rendered by `assets/knowledge-map.js` (an explorable network styled after the Blog knowledge map) on `/academy/` and each subject page. |
| `_data/agents.yml` | this site | Standalone agents: repository, detail page, optional demo video, one-sentence summary, copyable prompt and any repository-documented native install. Shared by the agent pages, the Plugin page and the AI Agent Team page. |

Registry descriptions are English. Each Registry placement in `_data/hub.yml`
carries a reviewed `zh_summary`, so Chinese cards and search never show the
English description; capability identifiers and limitations are not shown on
Chinese cards, which instead point to the English technical index.

`tools/hub_data.py --check` (also run by `tests/test_hub.py` and CI) fails when
the mirror drifts from `/aipe.json`, when a Registry capability is not placed
exactly once, or when an ID, file or URL does not resolve. A Registry refresh that
adds a capability therefore needs a one-line placement in `_data/hub.yml` in the
same reviewed PR. A new Academy lesson not yet placed in a stage only produces a
warning: `/academy/` lists it automatically under "More from the catalogue".

### Academy language separation

The Academy has two single-language entry points rendered by
`_layouts/academy.html`: `/academy/` (the generated, hash-locked
`academy/index.md`) lists lessons whose front matter says `lang: en`, and
`/zh/academy/` (the site-owned `zh/academy/index.md`) lists `lang: zh` lessons.
Neither falls back to the other language: a stage without a lesson in the page
language shows a planned state, and Prerequisite/Continue links on a lesson are
limited to lessons in the same language. The catalogue table is rebuilt from the
same filtered lessons; the generated bilingual table inside `academy/index.md` is
kept byte-for-byte but no longer displayed. Generated lessons still carry
`zh_url: /academy/foundations/prerequisite-path-zh/`; the navbar ignores those
fields on Academy pages and switches between the two entry points instead. A
future Academy refresh can drop them in `tools/sync_ecosystem.py`; that is a
hash-locked regeneration and needs its own reviewed PR. Wording inside lesson
bodies (for example "prerequisite path (中文)" in the English foundations outline)
is canonical Academy content and is corrected in AIPE Academy, not here.
`aipe.md` and `aipe.json` keep their role as the agent- and machine-readable
Registry interfaces; the installable AIPE Plugin is planned
([architecture note](aipe-plugin-architecture.md)) and the site labels it so.

Former `Resources` navigation was replaced without moving any page. `/resources/`
and `/power/` (previously unpublished) now redirect to `/hub/` and
`/engineering/`, and their Chinese equivalents likewise.

## Content ownership and URL preservation

`_data/blog-ownership.json` classifies all current English/Chinese posts as
LEARN, RESEARCH, BUILD or NEWS with an ownership decision. Classification does
not automatically move an article. Most current posts are educational tutorials;
editorial categories remain available for future posts.

Each post also records its destination (LEARN → Academy, RESEARCH →
Explorations, BUILD → Hub, NEWS → News), its target Academy stage and a migration
wave; `tools/content_data.py --check` validates the map. The waves, the per-article
procedure and the interim presentation are documented in
[content-migration-map.md](content-migration-map.md).

The English buck-converter tutorial is the first migration pilot. Academy holds
the attributed editable teaching source and an open Python lab. The original
website URL retains its historical article, figures and interactive explorer;
its canonical tag and notice point to the Academy lesson. This historical copy
is intentionally retained to preserve existing links and functionality. Future
teaching corrections belong in Academy. Its Chinese counterpart and all other
posts retain their original paths pending individual migration reviews.

The Academy has no invented bilingual counterpart URLs. Equivalent-language SEO
links connect only `/academy/` and `/zh/academy/`; individual lessons omit them
unless translations are explicitly provided.

## Frontiers

AIPE Frontiers (`/frontiers/`, `/zh/frontiers/`; formerly Explorations, whose
URLs redirect from `legacy/`) is owned by this repository. Entries are Markdown files in the `explorations` collection
(`_explorations/`, Chinese in `_explorations/zh/`) using the front matter in
[exploration-template.md](exploration-template.md); shared statuses, evidence
kinds and principles are in `_data/explorations.yml`. An entry may link Hub
artifacts it could use or has produced (`hub.uses`, `hub.produces`, IDs from
`_data/hub.yml`). The link never changes an artifact's maturity: an artifact an
investigation produces enters the Hub through the normal Registry or
`_data/hub.yml` review with its own status. Explorations that link Hub artifacts
are listed on the Hub overview, and every entry appears in the client-side search
index of its own language.

## Delivery boundary

**Update, 2026-12-04 (pin moved to `v0.3.2` on 2026-12-09, see above).** The Registry snapshot was then the published release
`v0.2.1` of [AIPE-Labs/AIPE-Registry](https://github.com/AIPE-Labs/AIPE-Registry)
(commit `86c19ba`), recorded in `_data/ecosystem-lock.json`. The release tag was
used rather than `main`, because builds follow reviewed, immutable revisions;
changes listed as unreleased in the Registry changelog (AIPE-Doc at its AIPE-Labs
address, newer pins) arrive with the next Registry release. Most capability
repositories now live under the `AIPE-Labs` organisation; the historical id
`aipe.design-agent` is gone (it is `aipe.electrical-design`) and
`aipe.magnetics-design` is new. The Academy stays at its pinned revision. The
paragraph below describes the state at the first integration and is kept for
the record.

This change does not deploy or merge the site. Core and Registry initialization
are implemented locally but their upstream repositories were empty and GitHub
refused forks. Until a maintainer supplies an initial baseline, Registry snapshots
represent the reviewed local integration, not a published Registry release. The
source lock records this limitation; it must not claim a remotely available tag.
After those PRs merge, refresh from published commits and review the resulting
website diff. Existing AIPS names remain transitional; no legacy repository is
deleted or archived.
