import datetime
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("content_data", ROOT/"tools/content_data.py")
content_data = importlib.util.module_from_spec(spec)
spec.loader.exec_module(content_data)

SKIP_DIRS = {"_site", "vendor", ".git", ".jekyll-cache", ".bundle", "images", "videos", "accessories",
             "tools", "tests", "_includes", "_layouts", "assets", ".ecosystem-sources", ".claude", "node_modules"}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".svg", ".pdf", ".gif"}
ENTRY = "_explorations/autonomous-dc-network-stability.md"
ENTRY_ZH = "_explorations/zh/autonomous-dc-network-stability.md"
TODAY = datetime.date(2026, 10, 8)


def ignore(folder, names):
    return [n for n in names if n in SKIP_DIRS or Path(n).suffix.lower() in SKIP_SUFFIXES]


class ContentDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pristine = tempfile.TemporaryDirectory()
        cls.base = Path(cls.pristine.name)/"site"
        shutil.copytree(ROOT, cls.base, ignore=ignore)
        (cls.base/"_includes").mkdir()                 # the figures that published topics name must exist
        for figure in (ROOT/"_includes").glob("efig-*.html"):
            shutil.copy(figure, cls.base/"_includes")

    @classmethod
    def tearDownClass(cls):
        cls.pristine.cleanup()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)/"site"
        shutil.copytree(self.base, self.root)

    def tearDown(self):
        self.temp.cleanup()

    def fresh(self):
        self.tearDown(); self.setUp()

    def edit_entry(self, relative, change, body=None):
        path = self.root/relative
        meta, text = content_data.split_front_matter(path)
        change(meta)
        if body:
            text = body(text)
        path.write_text("---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---" + text, encoding="utf-8")

    def errors(self):
        return "\n".join(content_data.validate(self.root))

    def test_repository_content_is_valid(self):
        self.assertEqual(content_data.validate(ROOT), [])

    def test_status_needs_its_evidence(self):
        self.edit_entry(ENTRY, lambda m: m.update(status="simulated"))
        self.assertIn("status simulated needs recorded simulation evidence", self.errors())

    def test_refuted_needs_some_evidence(self):
        self.edit_entry(ENTRY, lambda m: m.update(status="refuted"))
        self.assertIn("status refuted needs one of", self.errors())

    def test_reproducible_evidence_must_link_its_files(self):
        item = {"kind": "simulation", "summary": "Eigenvalue sweep", "date": TODAY}
        self.edit_entry(ENTRY, lambda m: m.update(status="simulated", evidence=[item]))
        self.assertIn("simulation evidence must link to its files or data", self.errors())

    def test_human_review_names_the_reviewer(self):
        item = {"kind": "human-review", "summary": "Checked the derivation", "date": TODAY}
        self.edit_entry(ENTRY, lambda m: m.update(status="human-reviewed", evidence=[item]))
        self.assertIn("human-review evidence must name the reviewer", self.errors())

    def test_supported_status_passes_when_translations_agree(self):
        item = {"kind": "literature", "summary": "Mapped prior impedance criteria", "date": TODAY}
        for relative in (ENTRY, ENTRY_ZH):
            self.edit_entry(relative, lambda m: m.update(status="under-investigation", evidence=[item], finding="Prior criteria apply at one interface only."))
        self.assertEqual(self.errors(), "")

    def test_translations_must_agree_on_status(self):
        item = {"kind": "literature", "summary": "Mapped prior impedance criteria", "date": TODAY}
        self.edit_entry(ENTRY, lambda m: m.update(status="under-investigation", evidence=[item]))
        self.assertIn("translations disagree on status", self.errors())

    def test_featured_needs_evidence(self):
        self.edit_entry(ENTRY, lambda m: m.update(featured=True))
        self.assertIn("only explorations with recorded evidence can be featured", self.errors())

    def test_required_sections_present_and_ordered(self):
        self.edit_entry(ENTRY, lambda m: None, body=lambda t: t.replace("## Preliminary findings", "## Results"))
        self.assertIn("missing sections ['Preliminary findings']", self.errors())

    def test_sections_out_of_order_are_reported(self):
        def swap(text):
            return text.replace("## Hypothesis", "## TMP").replace("## Research question", "## Hypothesis").replace("## TMP", "## Research question")
        self.edit_entry(ENTRY, lambda m: None, body=swap)
        self.assertIn("required sections are out of order", self.errors())

    # ── The second form of a topic: open-data comparison, hardware stage, software-stage line ──
    ROW = {"id": "H1", "prediction": "The transformer core loss is 21.5 W.", "quantity": "Core loss", "operating_point": "10 kW, 100 kHz",
           "predicted": {"value": 21.5, "low": 17.0, "high": 26.0, "unit": "W", "dominated_by": "The loss model's fit error."},
           "build": "The transformer on the selected core.", "measurement": "Calorimetry.", "instrument": {"class": "Calorimeter", "requirement": "1 W uncertainty"},
           "criterion": {"confirmed": "Inside 17 to 26 W.", "refuted": "Outside 17 to 26 W.", "inconclusive": "Uncertainty above 9 W."}}
    COMPARISON = {"kind": "open-data-comparison", "summary": "Model against measured loss", "date": TODAY, "link": "https://example.org/x",
                  "dataset": {"name": "MagNet", "source": "Princeton", "licence": "MIT"}}
    COMPARISON_PINNED = "https://github.com/example/research/tree/" + "a" * 40 + "/comparison"

    def second_form(self, change=lambda m: None, rows=None, zh=False):
        import copy
        def apply(meta):
            meta.update(schema=2, status="compared-with-open-data", evidence=[dict(self.COMPARISON)], finding="The model is 12 % low.",
                        limits="Sinusoidal flux only.", open_software=["Repeat the comparison at a second temperature."],
                        hardware_stage=copy.deepcopy([self.ROW] if rows is None else rows))
            change(meta)
        self.edit_entry(ENTRY, apply)
        if zh:
            self.edit_entry(ENTRY_ZH, apply)

    def test_second_form_passes_with_a_complete_hardware_stage(self):
        self.second_form(lambda m: m.update(software_stage_complete=True, open_software=[]), zh=True)
        self.assertEqual(self.errors(), "")

    def test_open_data_comparison_names_its_data_set_and_links_its_files(self):
        self.second_form(lambda m: m["evidence"][0].pop("dataset"))
        self.assertIn("open-data-comparison evidence must name the data set (name, source, licence missing)", self.errors())
        self.fresh()
        self.second_form(lambda m: m["evidence"][0].pop("link"))
        self.assertIn("open-data-comparison evidence must link to its files or data", self.errors())

    def test_open_data_status_is_not_reached_by_a_simulation_alone(self):
        sim = {"kind": "simulation", "summary": "Sweep", "date": TODAY, "link": "https://example.org/x"}
        self.second_form(lambda m: m.update(evidence=[sim]))
        self.assertIn("status compared-with-open-data needs recorded open-data-comparison evidence", self.errors())

    def test_every_topic_has_the_one_form(self):
        self.edit_entry(ENTRY, lambda m: m.pop("schema"))
        self.assertIn("every topic uses schema: 2", self.errors())
        for field in ("intro", "limits"):
            self.fresh()
            self.edit_entry(ENTRY, lambda m: m.pop(field))
            self.assertIn(f"{field} is missing", self.errors())
        self.fresh()
        self.edit_entry(ENTRY, lambda m: m.update(intro="I" * 601))
        self.assertIn("intro is 601 characters (at most 600)", self.errors())
        self.fresh()
        self.edit_entry(ENTRY, lambda m: m.update(done="What was done."))
        self.assertIn("done is replaced by done_items", self.errors())

    def test_only_a_concept_may_have_no_result(self):
        meta, _ = content_data.split_front_matter(ROOT/ENTRY)
        self.assertEqual((meta["status"], "finding" in meta), ("concept", False))
        self.second_form(lambda m: m.pop("finding"))
        self.assertIn("finding is missing", self.errors())

    def test_done_items_say_how_each_was_checked(self):
        item = {"text": "Compared the model with the data.", "check": "recomputed by a separate checker"}
        for rows, message in (([item], "done_items needs 2 to 6 rows"), ([item] * 7, "done_items needs 2 to 6 rows"),
                              ([item, {"text": "Fitted a correction."}], "done_items[1]: check is missing"),
                              ([item, dict(item, text="T" * 141)], "done_items[1]: text is 141 characters (at most 140)"),
                              ([item, dict(item, check="C" * 91)], "done_items[1]: check is 91 characters (at most 90)")):
            self.edit_entry(ENTRY, lambda m: m.update(done_items=rows))
            self.assertIn(message, self.errors())
            self.fresh()
        self.edit_entry(ENTRY, lambda m: m.update(done_items=[item, item]))
        self.assertEqual(self.errors(), "")

    def test_open_software_must_not_be_empty_while_the_software_stage_is_open(self):
        self.edit_entry(ENTRY, lambda m: m.update(open_software=[]))
        self.assertIn("open_software is empty although the software stage is not complete", self.errors())
        for complete_rows in ([], ["Other modulation schemes: the next topic."]):     # complete: rows are what comes next, or none
            self.fresh()
            self.second_form(lambda m: m.update(software_stage_complete=True, open_software=complete_rows))
            self.assertNotIn("open_software", self.errors())
        for rows, message in ((["x"] * 6, "at most 5 rows"), (["R" * 141], "open_software[0] is 141 characters (at most 140)"), (None, "open_software must be a list")):
            self.fresh()
            self.edit_entry(ENTRY, lambda m: m.update(open_software=rows))
            self.assertIn(message, self.errors())

    def test_hardware_row_needs_a_number_an_instrument_and_a_criterion(self):
        import copy
        for field, message in (("predicted", "predicted needs a number"), ("instrument", "instrument needs its class"),
                               ("criterion", "criterion needs confirmed, refuted and inconclusive")):
            row = copy.deepcopy(self.ROW); row[field] = {}
            self.second_form(rows=[row])
            self.assertIn(message, self.errors(), field)
            self.fresh()
        row = copy.deepcopy(self.ROW); row.pop("measurement")
        self.second_form(rows=[row])
        self.assertIn("measurement is missing", self.errors())
        self.fresh()
        row = copy.deepcopy(self.ROW); row["predicted"]["low"] = 30
        self.second_form(rows=[row])
        self.assertIn("low <= value <= high", self.errors())
        self.fresh()
        row = copy.deepcopy(self.ROW); row["criterion"]["inconclusive"] = " "
        self.second_form(rows=[row])
        self.assertIn("criterion needs confirmed, refuted and inconclusive", self.errors())

    def test_limits_are_short_and_the_page_owns_the_hardware_section(self):
        self.second_form(lambda m: m.update(limits="Long. " * 80))
        self.assertIn("limits is 479 characters (at most 400)", self.errors())
        self.fresh()
        self.second_form()
        self.edit_entry(ENTRY, lambda m: None, body=lambda t: t + "\n## Hardware stage (to be validated)\n\nText.\n")
        self.assertIn("remove the section from the body", self.errors())

    def test_evidence_link_into_a_git_host_names_a_commit(self):
        self.second_form(lambda m: m["evidence"][0].update(link="https://github.com/example/research/tree/main/comparison"))
        self.assertIn("must name a commit (40 characters), not a branch", self.errors())
        self.fresh()
        self.second_form(lambda m: m["evidence"][0].update(link=self.COMPARISON_PINNED))
        self.assertNotIn("must name a commit", self.errors())

    def test_hardware_rows_may_be_undefined_until_the_software_stage_is_complete(self):
        self.second_form(rows=[])                      # no rows yet: the page says they are to be defined
        self.assertNotIn("hardware_stage", self.errors())
        self.fresh()
        self.second_form(lambda m: m.update(software_stage_complete=True, open_software=[]), rows=[])
        self.assertIn("software_stage_complete needs the hardware stage filled in", self.errors())
        self.fresh()
        self.second_form(lambda m: m.update(software_stage_complete=True, open_software=[],
                                            hardware_stage_note="Nothing here needs hardware: the question is about a data format."), rows=[])
        self.assertEqual(self.errors().replace("exploration autonomous-dc-network-stability: translations disagree on status ['compared-with-open-data', 'concept']", "")
                         .replace("exploration autonomous-dc-network-stability: translations disagree on software_stage_complete [False, True]", "").strip(), "")

    def test_second_form_cannot_grow_into_a_report(self):
        import copy
        self.second_form(lambda m: m.update(finding="F" * 201))
        self.assertIn("finding is 201 characters (at most 200)", self.errors())
        for path, limit in ((("prediction",), 160), (("quantity",), 140), (("operating_point",), 140), (("build",), 140),
                            (("measurement",), 140), (("predicted", "dominated_by"), 140), (("instrument", "class"), 120),
                            (("instrument", "requirement"), 160), (("criterion", "refuted"), 100)):
            self.fresh()
            row = copy.deepcopy(self.ROW)
            target = row
            for key in path[:-1]:
                target = target[key]
            target[path[-1]] = "x" * (limit + 1)
            self.second_form(rows=[row])
            self.assertIn(f"{'.'.join(path)} is {limit + 1} characters (at most {limit})", self.errors())
            self.fresh()
            target[path[-1]] = "x" * limit
            self.second_form(rows=[row])
            self.assertNotIn("characters (at most", self.errors())
        self.fresh()
        rows = [dict(copy.deepcopy(self.ROW), id=f"H{n}") for n in range(1, 5)]
        self.second_form(rows=rows)
        self.assertIn("hardware_stage has 4 rows (at most 3)", self.errors())

    def test_a_ratio_has_an_empty_unit(self):
        import copy
        row = copy.deepcopy(self.ROW); row["predicted"].update(value=1.87, low=1.68, high=2.05, unit="")
        self.second_form(rows=[row])
        self.assertNotIn("hardware_stage[0]", self.errors())
        self.fresh()
        row["predicted"]["unit"] = "1"
        self.second_form(rows=[row])
        self.assertIn('a ratio has an empty unit, not "1"', self.errors())
        self.fresh()
        row["predicted"].pop("unit")
        self.second_form(rows=[row])
        self.assertIn("predicted needs a number", self.errors())

    def test_test_plan_link_names_a_commit_in_github(self):
        good = "https://github.com/example/research/blob/" + "a" * 40 + "/topics/001/HARDWARE-STAGE.md"
        self.second_form(lambda m: m.update(hardware_stage_link=good))
        self.assertNotIn("hardware_stage_link", self.errors())
        for bad in ("https://github.com/example/research/blob/main/HARDWARE-STAGE.md", "https://example.org/plan", "/hub/"):
            self.fresh()
            self.second_form(lambda m: m.update(hardware_stage_link=bad))
            self.assertIn("hardware_stage_link must be a link into GitHub at a full commit", self.errors())
        self.fresh()
        self.second_form(lambda m: m.update(hardware_stage_link=good, hardware_stage_note="Nothing needs hardware."), rows=[])
        self.assertIn("hardware_stage_link needs hardware rows", self.errors())

    def test_software_stage_complete_needs_evidence_and_a_filled_hardware_stage(self):
        lit = {"kind": "literature", "summary": "Read", "date": TODAY}
        self.second_form(lambda m: m.update(status="under-investigation", evidence=[lit], software_stage_complete=True))
        self.assertIn("software_stage_complete needs one of model, simulation, open-data-comparison evidence", self.errors())
        self.fresh()
        self.second_form(lambda m: m.update(software_stage_complete=True), rows=[])
        self.assertIn("software_stage_complete needs the hardware stage filled in", self.errors())

    def test_figures_of_published_topics_are_drawn_from_a_recorded_result_file(self):
        """A research figure (an include named efig-*) is written by a script from a result file at a commit; the
        record names both, so a figure cannot be typed in or outlive its script."""
        records = yaml.safe_load((ROOT/"_data/exploration_figures.yml").read_text(encoding="utf-8"))
        used = set()
        for path in content_data.exploration_files(ROOT):
            meta, _ = content_data.split_front_matter(path)
            for name in meta.get("figures") or []:
                self.assertTrue(name.startswith("efig-"), f"{path.name}: {name} is not a research figure")
                used.add(name[:-len(".html")])
        self.assertEqual(used, set(records))
        for name, rec in records.items():
            self.assertRegex(rec["commit"], r"^[0-9a-f]{40}$", name)
            self.assertRegex(rec["sha256"], r"^[0-9a-f]{64}$", name)
            self.assertTrue((ROOT/rec["script"]).is_file(), name)
            self.assertIn("Generated by " + rec["script"], (ROOT/"_includes"/f"{name}.html").read_text(encoding="utf-8"), name)

    def test_closed_inconclusive_needs_some_evidence_and_concepts_stay_as_they_are(self):
        self.edit_entry(ENTRY, lambda m: m.update(status="closed-inconclusive"))
        self.assertIn("status closed-inconclusive needs one of", self.errors())
        for name in (ENTRY, "_explorations/semiconductor-ageing-from-operational-data.md"):
            meta, _ = content_data.split_front_matter(ROOT/name)
            self.assertEqual((meta["status"], meta["evidence"], meta["hardware_stage"]), ("concept", [], []), name)

    def test_hub_links_must_resolve(self):
        self.edit_entry(ENTRY, lambda m: m["hub"].update(produces=["site.invented-model"]))
        self.assertIn("hub.produces site.invented-model is not placed", self.errors())

    def test_background_reading_stays_in_language(self):
        self.edit_entry(ENTRY_ZH, lambda m: m["learn"].append({"title": "x", "url": "/power/microgrids/"}))
        self.assertIn("learn URL /power/microgrids/ is not in zh", self.errors())

    def test_permalink_follows_language_folder(self):
        self.edit_entry(ENTRY_ZH, lambda m: m.update(permalink="/frontiers/autonomous-dc-network-stability/"))
        self.assertIn("permalink must be /zh/frontiers/autonomous-dc-network-stability/", self.errors())

    def edit_ownership(self, change):
        path = self.root/content_data.OWNERSHIP
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def test_every_post_is_classified(self):
        self.edit_ownership(lambda d: d["posts"].pop(0))
        self.assertIn("is not classified", self.errors())

    def test_learn_posts_name_an_academy_stage(self):
        self.edit_ownership(lambda d: d["posts"][0].update(academy_stage="quantum"))
        self.assertIn("LEARN posts need an academy_stage", self.errors())

    def test_migration_needs_canonical_notice(self):
        def change(data):
            entry = next(p for p in data["posts"] if p["source"].endswith("boost-converter-from-zero-to-everything.md") and p["language"] == "en")
            entry["migration_status"] = "migrated"
        self.edit_ownership(change)
        self.assertIn("migrated posts need an external canonical owner and an academy_source notice", self.errors())


if __name__ == "__main__":
    unittest.main()
