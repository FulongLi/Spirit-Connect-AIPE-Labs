import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("hub_data", ROOT/"tools/hub_data.py")
hub_data = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hub_data)

SKIP_DIRS = {"_site", "vendor", ".git", ".jekyll-cache", ".bundle", "images", "videos", "accessories",
             "tools", "tests", "_includes", "_layouts", ".ecosystem-sources", ".claude", "node_modules"}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".svg", ".pdf", ".gif"}


def ignore(folder, names):
    return [n for n in names if n in SKIP_DIRS or Path(n).suffix.lower() in SKIP_SUFFIXES]


class HubDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pristine = tempfile.TemporaryDirectory()
        cls.base = Path(cls.pristine.name)/"site"
        shutil.copytree(ROOT, cls.base, ignore=ignore)

    @classmethod
    def tearDownClass(cls):
        cls.pristine.cleanup()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)/"site"
        shutil.copytree(self.base, self.root)

    def tearDown(self):
        self.temp.cleanup()

    def edit_yaml(self, relative, change):
        path = self.root/relative
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")

    def errors(self):
        return "\n".join(hub_data.validate(self.root)[0])

    def test_repository_hub_data_is_valid(self):
        errors, warnings = hub_data.validate(ROOT)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_mirror_is_byte_identical_to_registry_endpoint(self):
        self.assertEqual((ROOT/"_data/registry.json").read_bytes(), (ROOT/"aipe.json").read_bytes())

    def test_mirror_drift_is_reported(self):
        (self.root/"_data/registry.json").write_text("{}", encoding="utf-8")
        self.assertIn("differs from aipe.json", self.errors())

    def test_new_registry_capability_must_be_placed(self):
        index = json.loads((self.root/"aipe.json").read_text(encoding="utf-8"))
        extra = dict(index["capabilities"][0], id="aipe.new-capability")
        index["capabilities"].append(extra)
        payload = json.dumps(index).encode("utf-8")
        (self.root/"aipe.json").write_bytes(payload)
        (self.root/"_data/registry.json").write_bytes(payload)
        self.assertIn("aipe.new-capability must be placed exactly once", self.errors())

    def test_unknown_registry_id_is_reported(self):
        self.edit_yaml("_data/hub.yml", lambda d: d["artifacts"].append({"registry": "aipe.missing", "category": "data", "domains": []}))
        self.assertIn("not in aipe.json", self.errors())

    def test_unknown_domain_and_category_are_reported(self):
        def change(data):
            data["artifacts"][0]["domains"] = ["plasma"]
            data["artifacts"][1]["category"] = "widgets"
        self.edit_yaml("_data/hub.yml", change)
        errors = self.errors()
        self.assertIn("unknown domains ['plasma']", errors)
        self.assertIn("unknown category widgets", errors)

    def test_site_artifact_needs_both_languages_and_real_files(self):
        def change(data):
            item = next(a for a in data["artifacts"] if a.get("id") == "site.llc-fha-gain")
            del item["description"]["zh"]
            item["files"].append("/assets/downloads/missing.m")
        self.edit_yaml("_data/hub.yml", change)
        errors = self.errors()
        self.assertIn("description needs en and zh", errors)
        self.assertIn("missing file /assets/downloads/missing.m", errors)

    def test_unresolved_and_untranslated_links_are_reported(self):
        def change(data):
            item = next(a for a in data["artifacts"] if a.get("id") == "site.dab-reference")
            item["links"] = [{"url": "/no/such/page/", "label": {"en": "x", "zh": "x"}, "localised": True}]
        self.edit_yaml("_data/hub.yml", change)
        errors = self.errors()
        self.assertIn("unresolved URL /no/such/page/", errors)
        self.assertIn("no Chinese counterpart for /no/such/page/", errors)

    def test_academy_stage_must_reference_generated_lessons(self):
        self.edit_yaml("_data/academy.yml", lambda d: d["stages"][0]["lessons"].append("/academy/foundations/invented/"))
        self.assertIn("no generated lesson at /academy/foundations/invented/", self.errors())

    def test_unstaged_lesson_is_a_warning_not_an_error(self):
        lesson = "/academy/power-electronics/systems-applications/"
        self.edit_yaml("_data/academy.yml", lambda d: [stage["lessons"].remove(lesson) for stage in d["stages"] if lesson in stage["lessons"]])
        errors, warnings = hub_data.validate(self.root)
        self.assertEqual(errors, [])
        self.assertTrue(any("systems-applications" in w for w in warnings))

    def test_academy_stage_labels_need_both_languages(self):
        self.edit_yaml("_data/academy.yml", lambda d: d["stages"][0]["title"].pop("zh"))
        self.assertIn("academy stage foundations: title needs en and zh", self.errors())

    def test_registry_placement_needs_chinese_summary(self):
        def change(data):
            item = next(a for a in data["artifacts"] if a.get("registry") == "aipe.sketch")
            del item["zh_summary"]
        self.edit_yaml("_data/hub.yml", change)
        self.assertIn("aipe.sketch: needs a zh_summary", self.errors())

    def test_agent_cards_need_both_languages_and_real_pages(self):
        def change(data):
            data[1]["page"] = "/resources/ai-agent-team/missing-agent/"
            del data[2]["summary"]["zh"]
            data[0]["status"] = "finished"
        self.edit_yaml("_data/agents.yml", change)
        errors = self.errors()
        self.assertIn("agent pcb-agent: unresolved URL /resources/ai-agent-team/missing-agent/", errors)
        self.assertIn("agent ieee-paper-agent: summary needs en and zh", errors)
        self.assertIn("agent sketch: unknown status finished", errors)

    def test_agent_prompt_reads_its_own_repository(self):
        self.edit_yaml("_data/agents.yml", lambda d: d[1]["prompt"].update(en="Design my board."))
        self.assertIn("agent pcb-agent: en prompt must point the coding agent to https://github.com/AIPE-Labs/AIPE-PCB-Agent", self.errors())

    def test_native_plugin_prompt_names_the_product(self):
        def change(data):
            data[0]["prompt"]["en"] = "Draw my circuit."
            data[0]["install"]["plugin"]["marketplace"] = "FulongLi/AIPE-Sketch"
            data[0]["install"]["plugin"]["id"] = "aipe-sketcher"
        self.edit_yaml("_data/agents.yml", change)
        errors = self.errors()
        self.assertIn("agent sketch: en prompt must name AIPE Sketcher", errors)
        self.assertNotIn("agent sketch: zh prompt", errors)
        self.assertIn("agent sketch: plugin marketplace must be the repository https://github.com/FulongLi/AIPE-Sketcher", errors)
        self.assertIn("agent sketch: plugin id must be <plugin>@<marketplace>", errors)

    def test_agent_licence_links_the_repository(self):
        def change(data):
            data[0]["licence"]["url"] = "https://opensource.org/licenses/MIT"
            del data[0]["licence"]["label"]["zh"]
        self.edit_yaml("_data/agents.yml", change)
        errors = self.errors()
        self.assertIn("agent sketch: licence url must be in the repository", errors)
        self.assertIn("agent sketch: licence label needs en and zh", errors)

    def test_hub_cards_need_both_languages_and_known_status(self):
        def change(data):
            item = next(a for a in data["artifacts"] if a.get("registry") == "aipe.sketch")
            del item["card"]["summary"]["zh"]
            item["card"]["status"] = "finished"
        self.edit_yaml("_data/hub.yml", change)
        errors = self.errors()
        self.assertIn("aipe.sketch: card summary needs en and zh", errors)
        self.assertIn("unknown card status finished", errors)
        self.assertIn("aipe.sketch: a Registry card takes its status from the Registry, not from card.status", errors)

    def test_hub_cards_only_in_public_categories(self):
        def change(data):
            item = next(a for a in data["artifacts"] if a.get("id") == "site.llc-fha-gain")
            item["card"] = {"summary": {"en": "x", "zh": "x"}}
        self.edit_yaml("_data/hub.yml", change)
        self.assertIn("only artifacts in a Hub category can carry a card", self.errors())

    def test_every_hub_category_shows_a_card(self):
        def change(data):
            for item in data["artifacts"]:
                if item["category"] == "workflows":
                    item.pop("card", None)
        self.edit_yaml("_data/hub.yml", change)
        self.assertIn("categories.workflows: needs at least one artifact with a card", self.errors())

    def test_tools_page_shows_every_graduated_design_flow_tool(self):
        """/hub/tools/ and /hub/workflows/ list every graduated design-flow capability whose Registry type is
        tool, agent or skill collection; the catalogue of external tools stays placed without a card."""
        hub = yaml.safe_load((ROOT/"_data/hub.yml").read_text(encoding="utf-8"))
        placed = {a.get("registry"): a for a in hub["artifacts"] if a.get("registry")}
        registry = json.loads((ROOT/"aipe.json").read_text(encoding="utf-8"))["capabilities"]
        stages = json.loads((ROOT/"graduation.json").read_text(encoding="utf-8"))["capabilities"]
        expected = [r["id"] for r in registry if r["type"] in {"tool", "agent", "skill_collection"}
                    and stages[r["id"]]["stage"] == "graduated" and stages[r["id"]]["group"] == "design-flow"]
        self.assertGreaterEqual(len(expected), 8)
        for capability in expected:
            self.assertIn("card", placed[capability], capability)
            self.assertNotIn("status", placed[capability]["card"], capability)
        self.assertNotIn("card", placed["aipe.open-source-catalogue"])

    def test_knowledge_graph_references_must_exist(self):
        def change(data):
            node = next(n for n in data["nodes"] if n["id"] == "pe.buck")
            node["requires"].append("pe.invented")
            node["lessons"].append("/academy/power-electronics/invented/")
            del node["title"]["zh"]
        self.edit_yaml("_data/knowledge_graph.yml", change)
        errors = self.errors()
        self.assertIn("knowledge graph node pe.buck: requires unknown topic pe.invented", errors)
        self.assertIn("knowledge graph node pe.buck: no generated lesson at /academy/power-electronics/invented/", errors)
        self.assertIn("knowledge graph node pe.buck: title needs en and zh", errors)

    def test_knowledge_graph_rejects_prerequisite_cycles(self):
        def change(data):
            node = next(n for n in data["nodes"] if n["id"] == "f.quantities")
            node["requires"] = ["pe.control"]
        self.edit_yaml("_data/knowledge_graph.yml", change)
        self.assertIn("knowledge graph: prerequisite cycle", self.errors())

    def test_academy_has_the_five_subjects_of_the_curriculum(self):
        """The Academy stages are the subjects of its knowledge graph, in its order, each with a page in both
        languages; the curriculum map the pages render covers the same subjects."""
        stages = yaml.safe_load((ROOT / "_data/academy.yml").read_text(encoding="utf-8"))["stages"]
        graph = json.loads((ROOT / "_data/academy_graph.json").read_text(encoding="utf-8"))
        domains = [d["id"] for d in sorted(graph["domains"], key=lambda d: d["order"])]
        self.assertEqual([s["key"] for s in stages], domains)
        self.assertEqual(len(stages), 5)
        self.assertEqual([s["number"] for s in stages], ["01", "02", "03", "04", "05"])
        curriculum = json.loads((ROOT / "_data/curriculum_map.json").read_text(encoding="utf-8"))
        self.assertEqual([s["domain"] for s in curriculum["subjects"]], domains)
        for stage in stages:
            self.assertTrue((ROOT / "academy-subjects" / f"{stage['key']}.md").is_file(), stage["key"])
            self.assertTrue((ROOT / "zh/academy" / f"{stage['key']}.md").is_file(), stage["key"])

    def test_deferred_subjects_and_modules_are_one_line_not_a_list(self):
        """A subject the Academy marks deferred shows one sentence and no module list; the deferred modules of
        a partly deferred subject are counted in one line and never listed."""
        import json
        subjects={s["domain"]:s for s in json.loads((ROOT/"_data/curriculum_map.json").read_text(encoding="utf-8"))["subjects"]}
        for d,s in subjects.items():       # whatever the plans are at the pinned revision, they agree with the modules
            self.assertIn(s["plan"],{"active","partly-deferred","deferred"},d)
            self.assertEqual(s["modules_deferred"],sum(m["deferred"] for m in s["modules"]))
            if s["plan"]=="deferred": self.assertTrue(all(m["deferred"] for m in s["modules"]))
            if s["plan"]=="active": self.assertEqual(s["modules_deferred"],0,d)
        include=(ROOT/"_includes/academy-curriculum.html").read_text(encoding="utf-8")
        self.assertLess(include.index("{%- if m.deferred -%}{%- continue -%}"),include.index("cm_empty | push: m"))
        layout=(ROOT/"_layouts/academy-subject.html").read_text(encoding="utf-8")
        self.assertEqual(layout.count("{%- unless cm_subject.plan == 'deferred' %}"),2)   # the map, and the two sections
        self.assertLess(layout.index("unless cm_subject.plan == 'deferred'"),layout.index('id="lessons"'))

    def test_curriculum_map_shows_what_exists_and_links_only_that(self):
        """Every lesson and article the map links is a page of this site; planned lessons carry no address; the
        state line's numbers add up; every article is one of the site's own posts."""
        import re
        curriculum = json.loads((ROOT / "_data/curriculum_map.json").read_text(encoding="utf-8"))
        lesson_urls = set()
        for path in (ROOT / "academy").glob("*.md"):
            match = re.search(r"^permalink: (\S+)$", path.read_text(encoding="utf-8"), flags=re.M)
            lesson_urls.add(match[1])
        posts = {"en": {p.name[11:-3] for p in (ROOT / "_posts").glob("*.md")},
                 "zh": {p.name[11:-3] for p in (ROOT / "_posts/zh").glob("*.md")}}
        articles = planned = 0
        for subject in curriculum["subjects"]:
            for module in subject["modules"]:
                self.assertEqual(module["total"], module["written"] + module["planned_count"], module["id"])
                self.assertEqual(module["planned_count"], len(module["planned"]), module["id"])
                planned += module["planned_count"]
                articles += len(module["articles"]["en"])
                for lang in ("en", "zh"):
                    for lesson in module["lessons"][lang]:
                        self.assertIn(lesson["url"], lesson_urls, module["id"])
                    for article in module["articles"][lang]:
                        prefix = "/resources/blog/" if lang == "en" else "/zh/resources/blog/"
                        self.assertTrue(article["url"].startswith(prefix), article["url"])
                        self.assertIn(article["url"].removeprefix(prefix).strip("/"), posts[lang], article["url"])
                for title in module["planned"]:
                    self.assertIsInstance(title, str)
        self.assertEqual(articles, curriculum["counts"]["external"])
        self.assertEqual(planned, curriculum["counts"].get("planned", 0))     # the key is absent when nothing is planned

    def test_academy_subject_needs_its_page(self):
        self.edit_yaml("_data/academy.yml", lambda d: next(s for s in d["stages"] if s["key"] == "renewable-energy").update(url="/academy/renewables/"))
        self.assertIn("academy stage renewable-energy: url must be /academy/renewable-energy/", self.errors())

    def test_knowledge_graph_resource_overlay_must_name_known_topics(self):
        self.edit_yaml("_data/knowledge_graph_resources.yml", lambda d: d.update({"pe.unicorn": [{"url": "/hub/", "localised": True, "label": {"en": "x", "zh": "x"}}]}))
        self.assertIn("knowledge_graph_resources.yml: unknown topic pe.unicorn", self.errors())

    def test_lesson_academic_references_must_exist(self):
        lesson = next((p for p in sorted((self.root / "academy").glob("*.md")) if "academic_references:" in p.read_text(encoding="utf-8")), None)
        if lesson is None:
            self.skipTest("no generated lesson cites academic references yet; run the Academy sync")
        text = lesson.read_text(encoding="utf-8").replace("academic_references:", "academic_references:\n- mit-0-000-1999", 1)
        lesson.write_text(text, encoding="utf-8")
        self.assertIn("unknown academic reference mit-0-000-1999", self.errors())

    def test_featured_positions_are_unique(self):
        def change(data):
            for item in data["artifacts"][:2]:
                item["featured"] = 1
        self.edit_yaml("_data/hub.yml", change)
        self.assertIn("featured positions must be unique", self.errors())


if __name__ == "__main__":
    unittest.main()
