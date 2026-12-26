"""Verify that Jekyll publishes raw Registry endpoints, every stable lesson URL, every Frontiers topic,
the five Academy subject pages, the Academy legacy redirects, the lesson-page academic references,
the Academia landing pages and main menu, the About partner logos, the Support AIPE pages (or their absence while hidden) and the newsletter subscription pages."""
import hashlib
import json
from pathlib import Path
import sys

import yaml

root = Path(__file__).resolve().parents[1]
site = Path(sys.argv[1])
for name in ("aipe.json", "aipe.md"):
    if (site/name).read_bytes() != (root/name).read_bytes():
        raise SystemExit(f"Registry endpoint changed during rendering: {name}")
# The Registry's task-first index is served unchanged, with every file it links, and /start/ renders it.
import re
llms = (root/"llms.txt").read_text(encoding="utf-8")
linked = sorted({link for link in re.findall(r"\]\(([^)\s]+)\)", llms) if not link.startswith("https://")})
cards = [link for link in linked if link.startswith("capabilities/")]
if not cards or len(cards) != len(list((root/"capabilities").glob("*.md"))):
    raise SystemExit("llms.txt does not link every capability card")
for name in ["llms.txt", *linked]:
    if not (site/name).is_file() or (site/name).read_bytes() != (root/name).read_bytes():
        raise SystemExit(f"Registry file is not served unchanged: /{name}")
# The Registry's design-flow diagram is served unchanged and shown, with alt text and a link to the text index,
# on the task page and the hub overview in both languages.
if (site/"flow.svg").read_bytes() != (root/"flow.svg").read_bytes():
    raise SystemExit("Registry file is not served unchanged: /flow.svg")
for shown in ("start/index.html", "zh/start/index.html", "hub/index.html", "zh/hub/index.html"):
    figure = re.search(r'<figure class="db-figure registry-flow">.*?</figure>', (site/shown).read_text(encoding="utf-8"), re.S)
    if not figure or 'src="/flow.svg"' not in figure[0] or 'href="/llms.txt"' not in figure[0] or not re.search(r'alt="[^"]{120,}"', figure[0]):
        raise SystemExit(f"/{shown} does not show the design-flow diagram with alt text and a link to the text index")
start = json.loads((root/"_data/registry_start.json").read_text(encoding="utf-8"))
pin = yaml.safe_load((root/"_data/registry_pin.yml").read_text(encoding="utf-8"))["registry"]
for prefix in ("", "zh/"):
    rendered = (site/prefix/"start/index.html").read_text(encoding="utf-8")
    if "{%" in rendered or rendered.count('class="card registry-start-card"') != len(start["start"]) or rendered.count("<tr>") != len(start["tasks"]) + 1:
        raise SystemExit(f"/{prefix}start/ does not show every task and capability of the Registry index")
    for row in start["start"]:
        if f">{row['status']}<" not in rendered:
            raise SystemExit(f"/{prefix}start/ does not show the Registry status of {row['capability']}")
    if f"AIPE-Registry {pin['tag']}" not in rendered or pin["commit"][:7] not in rendered or not all(d in rendered for d in start["verified_dates"]):
        raise SystemExit(f"/{prefix}start/ does not state its Registry release and the date of the verified marks")
    home = (site/prefix/"index.html").read_text(encoding="utf-8")
    if f'href="/{prefix}start/"' not in home or 'href="/llms.txt"' not in home:
        raise SystemExit(f"/{prefix} lacks the task entry or the /llms.txt line")
print(f"llms.txt served unchanged; {len(linked)} relative links resolve ({len(cards)} capability cards)")
references = {c["id"] for c in json.loads((root/"_data/academic_references.json").read_text(encoding="utf-8"))["courses"]} if (root/"_data/academic_references.json").is_file() else set()
for source in sorted((root/"academy").glob("*.md")):
    metadata = yaml.safe_load(source.read_text(encoding="utf-8").split("---",2)[1])
    target = site / metadata["permalink"].strip("/") / "index.html"
    rendered = target.read_text(encoding="utf-8")
    if "<h1>" not in rendered or "{%" in rendered:
        raise SystemExit(f"Unrendered Academy page: {target}")
    if metadata.get("lesson_status"):
        if metadata.get("canonical_source_url") and metadata["canonical_source_url"] not in rendered:
            raise SystemExit(f"Lesson page lacks its canonical GitHub source link: {target}")
        cited = metadata.get("academic_references") or []
        if cited:
            if "academy-academic-references" not in rendered or "not affiliated with or endorsed by MIT" not in rendered and "与 MIT 没有隶属关系" not in rendered:
                raise SystemExit(f"Lesson page lacks the external academic references panel: {target}")
            for ident in cited:
                if ident not in references:
                    raise SystemExit(f"Lesson cites unknown academic reference {ident}: {target}")
# Folded answers must be rendered: no raw "$$" in the visible text of a lesson, and a list inside the answers.
import html as _html
for lesson_page in sorted((site/"academy").glob("*/*/index.html")):
    rendered = lesson_page.read_text(encoding="utf-8")
    body = re.sub(r"<(script|style)\b.*?</\1>", "", rendered, flags=re.S)
    visible = _html.unescape(re.sub(r"<[^>]+>", " ", body))
    if "$$" in visible:
        raise SystemExit(f"Unrendered $$ in the text of {lesson_page.relative_to(site)}")
    for block in re.findall(r"<details\b.*?</details>", rendered, flags=re.S):
        if "<summary>Answers</summary>" in block or "<summary>答案</summary>" in block:
            if "<li>" not in block:
                raise SystemExit(f"Folded answers are not rendered as a list: {lesson_page.relative_to(site)}")
legacy = site/"resources/blog/buck-converter-from-zero-to-everything/index.html"
if not legacy.is_file():
    raise SystemExit("Migrated tutorial's legacy URL was lost")
academy = yaml.safe_load((root/"_data/academy.yml").read_text(encoding="utf-8"))
for stage in academy["stages"]:
    for prefix in ("", "/zh"):
        page = site / (prefix + stage["url"]).strip("/") / "index.html"
        if not page.is_file() or "<h1>" not in page.read_text(encoding="utf-8"):
            raise SystemExit(f"Academy subject page missing: {prefix}{stage['url']}")
for old, new in (("/academy/renewables/", "/academy/renewable-energy/"), ("/zh/academy/renewables/", "/zh/academy/renewable-energy/")):
    redirect = site/old.strip("/")/"index.html"
    if not redirect.is_file() or f'url={new}"' not in redirect.read_text(encoding="utf-8"):
        raise SystemExit(f"Former Academy subject URL does not redirect: {old} -> {new}")
FORMER_EXPLORATIONS = {lang + "/explorations/" + slug for lang in ("", "/zh")
                       for slug in ("", "autonomous-dc-network-stability/", "semiconductor-ageing-from-operational-data/")}
frontiers = ["/frontiers/", "/zh/frontiers/"]
for source in sorted((root/"_explorations").rglob("*.md")):
    frontiers.append(yaml.safe_load(source.read_text(encoding="utf-8").split("---",2)[1])["permalink"])
for url in frontiers:
    rendered = (site/url.strip("/")/"index.html").read_text(encoding="utf-8")
    if "<h1>" not in rendered or "{%" in rendered:
        raise SystemExit(f"Unrendered Frontiers page: {url}")
    # Frontiers was published as Explorations; every former URL must redirect. A topic opened after the rename
    # never had such a URL and gets none.
    old = url.replace("/frontiers/", "/explorations/", 1)
    if old not in FORMER_EXPLORATIONS:
        if (site/old.strip("/")/"index.html").is_file():
            raise SystemExit(f"{old} was never published and must not exist")
        continue
    redirect = site/old.strip("/")/"index.html"
    if not redirect.is_file() or f'url={url}"' not in redirect.read_text(encoding="utf-8"):
        raise SystemExit(f"Former Explorations URL does not redirect: {old} -> {url}")
for url in ("/subscribe/", "/zh/subscribe/"):
    rendered = (site/url.strip("/")/"index.html").read_text(encoding="utf-8")
    if 'id="newsletter-form"' not in rendered or "{%" in rendered or 'name="consent"' not in rendered:
        raise SystemExit(f"Subscription page incomplete: {url}")
for page in (site/"index.html", site/"zh/index.html"):
    if "/subscribe/" not in page.read_text(encoding="utf-8").split('class="footer"', 1)[1]:
        raise SystemExit(f"Footer lacks the Subscribe link: {page}")
# Academia leads to Research (Frontiers) and Education (Academy); the main menu has no Frontiers or Blog entry.
for prefix in ("", "/zh"):
    rendered = (site/(prefix + "/academia/").strip("/")/"index.html").read_text(encoding="utf-8")
    if "<h1>" not in rendered or "{%" in rendered:
        raise SystemExit(f"Unrendered Academia page: {prefix}/academia/")
    for target in ("/frontiers/", "/academy/", "/resources/blog/"):
        if f'href="{prefix}{target}"' not in rendered.split('class="section academia-section"', 1)[1].split('class="footer"', 1)[0]:
            raise SystemExit(f"Academia page does not link {prefix}{target}")
    home = (site/prefix.strip("/")/"index.html").read_text(encoding="utf-8")
    main_menu = home.split('id="mainmenu"', 1)[1].split("</nav>", 1)[0]
    for target in ("/academia/", "/frontiers/", "/academy/", "/hub/", "/hub/data/", "/hub/tools/", "/hub/workflows/", "/plugin/"):
        if f'href="{prefix}{target}"' not in main_menu:
            raise SystemExit(f"Main menu lacks {prefix}{target}")
    if f'href="{prefix}/resources/blog/"' in main_menu:
        raise SystemExit("Main menu still lists the Blog")
# Partners & Collaborations moved from the homepage to About: every partner logo renders on About only.
partners = yaml.safe_load((root/"_data/partners.yml").read_text(encoding="utf-8"))
for prefix in ("", "/zh"):
    home = (site/prefix.strip("/")/"index.html").read_text(encoding="utf-8")
    if "partner-marquee" in home or "collaboration-section" in home:
        raise SystemExit(f"Homepage still shows the partner or collaboration section: {prefix}/")
    about = (site/(prefix + "/company/about/").strip("/")/"index.html").read_text(encoding="utf-8")
    if 'id="partners"' not in about or "{%" in about:
        raise SystemExit(f"About page lacks Partners & Collaborations: {prefix}/company/about/")
    for partner in partners:
        if f'/images/general/{partner["image"]}"' not in about:
            raise SystemExit(f"About page lacks the {partner['alt_en']} logo: {prefix}/company/about/")
# Support AIPE is hidden while _data/support.yml says `visible: false`: the pages are not built, nothing links
# them and the sitemap omits them. When visible, it renders in both languages with its three areas; no payment
# link until one is configured.
support = yaml.safe_load((root/"_data/support.yml").read_text(encoding="utf-8"))
for prefix in ("", "/zh"):
    if not support["visible"]:
        if (site/(prefix + "/support/").strip("/")/"index.html").exists():
            raise SystemExit(f"Support page is published although it is hidden: {prefix}/support/")
        for page in site.rglob("*"):
            if page.suffix in {".html", ".xml", ".json", ".txt"} and f'{prefix}/support/' in page.read_text(encoding="utf-8", errors="ignore"):
                raise SystemExit(f"{page.relative_to(site)} still refers to the hidden {prefix}/support/")
        continue
    rendered = (site/(prefix + "/support/").strip("/")/"index.html").read_text(encoding="utf-8")
    if "<h1>" not in rendered or "{%" in rendered:
        raise SystemExit(f"Unrendered Support page: {prefix}/support/")
    for area in ('id="development"', 'id="contribute"', 'id="shop"'):
        if area not in rendered:
            raise SystemExit(f"Support page lacks {area}: {prefix}/support/")
    if not support["buy_me_a_coffee_url"] and "buymeacoffee.com" in rendered:
        raise SystemExit(f"Support page links a payment page that is not configured: {prefix}/support/")
    for link in support["contribute"]["links"]:
        if f'href="{link["url"]}"' not in rendered:
            raise SystemExit(f"Support page lacks the contribution link {link['url']}")
    main_menu = (site/prefix.strip("/")/"index.html").read_text(encoding="utf-8").split('id="mainmenu"', 1)[1].split("</nav>", 1)[0]
    if f'href="{prefix}/support/"' not in main_menu:
        raise SystemExit(f"Main menu lacks {prefix}/support/")
# Community requests: the pinned list is served unchanged, /community/ renders it in both languages (the empty
# state while the list is empty), the footer links the page, and no test fixture reaches the site.
community = (root/"community/requests.json").read_bytes()
if (site/"community/requests.json").read_bytes() != community or (root/"_data/community_requests.json").read_bytes() != community:
    raise SystemExit("Community request list is not served unchanged: /community/requests.json")
community_entries = json.loads(community)["requests"]
community_pin = yaml.safe_load((root/"_data/community_pin.yml").read_text(encoding="utf-8"))["community"]
for prefix in ("", "zh/"):
    rendered = (site/prefix/"community/index.html").read_text(encoding="utf-8")
    if "{%" in rendered or "<h1>" not in rendered or rendered.count('class="card community-request"') != len(community_entries):
        raise SystemExit(f"/{prefix}community/ does not render the pinned request list")
    if ("community-empty" in rendered) != (not community_entries):
        raise SystemExit(f"/{prefix}community/ shows the wrong state for a list of {len(community_entries)} requests")
    for needle in ("https://github.com/AIPE-Labs/AIPE-Community/discussions", 'href="/community/requests.json"', community_pin["commit"][:7], "info@spiritconnect.co.uk"):
        if needle not in rendered:
            raise SystemExit(f"/{prefix}community/ lacks {needle}")
    home = (site/prefix/"index.html").read_text(encoding="utf-8")
    if f'href="/{prefix}community/"' not in home.split("<footer", 1)[1]:
        raise SystemExit(f"Footer of /{prefix} does not link /{prefix}community/")
for page in site.rglob("*"):
    if page.suffix in {".html", ".json", ".xml", ".txt", ".md"} and "FIXTURE" in page.read_text(encoding="utf-8", errors="ignore"):
        raise SystemExit(f"A test fixture reached the site: {page.relative_to(site)}")
# News is hidden for now: not built, not linked, not in the sitemap. Page titles end with the public name.
for prefix in ("", "zh/"):
    if (site/prefix/"news/index.html").exists():
        raise SystemExit(f"/{prefix}news/ is published although it is hidden")
for page in site.rglob("*"):
    if page.suffix in {".html", ".xml", ".json", ".txt"} and re.search(r'["/>]news/["<]', page.read_text(encoding="utf-8", errors="ignore")):
        raise SystemExit(f"{page.relative_to(site)} still refers to the hidden news page")
title = re.search(r"<title>(.*?)</title>", (site/"company/about/index.html").read_text(encoding="utf-8"), re.S)[1]
if not title.strip().endswith("| AIPE Labs") or "Spirit Connect" in title:
    raise SystemExit(f"Page title does not end with the public name: {title}")
# Team and Careers are unpublished: no links to them, their URLs redirect and the sitemap omits them.
sitemap = (site/"sitemap.xml").read_text(encoding="utf-8")
site_url = yaml.safe_load((root/"_config.yml").read_text(encoding="utf-8"))["url"]
for prefix, about, contact in (("", "/company/about/", "/contact/"), ("/zh", "/zh/company/about/", "/zh/contact/")):
    for page, target in (("team", about), ("careers", contact)):
        url = f"{prefix}/company/{page}/"
        redirect = (site/url.strip("/")/"index.html").read_text(encoding="utf-8")
        if f'url={target}"' not in redirect:
            raise SystemExit(f"Former Company page does not redirect: {url} -> {target}")
        for linking in (site/prefix.strip("/")/"index.html", site/about.strip("/")/"index.html"):
            if f'href="{url}"' in linking.read_text(encoding="utf-8"):
                raise SystemExit(f"{linking} still links the unpublished {url}")
        if f"<loc>{site_url}{url}</loc>" in sitemap:
            raise SystemExit(f"Sitemap lists the unpublished {url}")
# Markdown endpoints without front matter stay raw files; their former page URLs redirect to them.
for url, target in (("/aipe/", "/aipe.md"), ("/legacy/aipe-resource-index-v0/", "/legacy/aipe-resource-index-v0.md")):
    if not (site/target.strip("/")).is_file():
        raise SystemExit(f"Raw Markdown endpoint missing: {target}")
    if f'url={target}"' not in (site/url.strip("/")/"index.html").read_text(encoding="utf-8"):
        raise SystemExit(f"{url} does not redirect to the raw endpoint {target}")
print("Public Registry endpoints, Academy URLs, subject pages, academic references, legacy redirects, Frontiers URLs, Academia pages and main menu, About partners, Support pages, subscription pages and the Company and Markdown-endpoint redirects verified")
