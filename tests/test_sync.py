import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("sync",ROOT/"tools/sync_ecosystem.py")
sync=importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.base=Path(self.temp.name)
        self.registry=self.base/"registry"
        self.academy=self.base/"academy"
        self.site=self.base/"site"
        for root in (self.registry,self.academy):
            (root/"generated").mkdir(parents=True)
        (self.academy/"curriculum").mkdir()
        body="# Test lesson\n\nAn original lesson.\n"
        (self.academy/"curriculum/lesson.md").write_text(body,encoding="utf-8")
        self.lesson={"slug":"test","domain":"power-electronics","url":"/academy/power-electronics/test/","source":"curriculum/lesson.md","sha256":hashlib.sha256(body.encode()).hexdigest(),"title":"Test","prerequisites":[],"next":[],"language":"en","status":"available","type":"lesson","estimated_time":20}
        self.save_catalogue()
        (self.registry/"generated/aipe.json").write_text(json.dumps({"schema_version":"0.1.0","capabilities":[{"id":"aipe.core"}]}),encoding="utf-8")
        (self.registry/"generated/aipe.md").write_text("# Registry\n",encoding="utf-8")

    def save_catalogue(self):
        (self.academy/"generated/lessons.json").write_text(json.dumps({"schema_version":"0.1.0","lessons":[self.lesson]}),encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_determinism_and_public_paths(self):
        first=sync.make_plan(self.registry,self.academy)
        self.assertEqual(first,sync.make_plan(self.registry,self.academy))
        sync.write_plan(first,self.site)
        self.assertEqual(sync.verify(self.site),4)
        self.assertIn(b"/academy/power-electronics/test/",first["academy/test.md"])

    def test_hash_mismatch_fails_before_writes(self):
        (self.academy/"curriculum/lesson.md").write_text("changed",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"Stale"):
            sync.make_plan(self.registry,self.academy)
        self.assertFalse(self.site.exists())

    def test_crlf_does_not_change_content_hash(self):
        p=self.academy/"curriculum/lesson.md"
        p.write_bytes(p.read_text(encoding="utf-8").encode().replace(b"\n",b"\r\n"))
        sync.make_plan(self.registry,self.academy)

    def test_slug_traversal(self):
        self.lesson["slug"]="../escape"
        self.save_catalogue()
        with self.assertRaisesRegex(ValueError,"Unsafe"):
            sync.make_plan(self.registry,self.academy)

    def test_missing_reference(self):
        self.lesson["next"]=["missing"]
        self.save_catalogue()
        with self.assertRaisesRegex(ValueError,"reference"):
            sync.make_plan(self.registry,self.academy)

    def test_source_liquid_rejected(self):
        p=self.academy/"curriculum/lesson.md"
        p.write_text("{% include secret %}",encoding="utf-8")
        self.lesson["sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
        self.save_catalogue()
        with self.assertRaisesRegex(ValueError,"Liquid"):
            sync.make_plan(self.registry,self.academy)

    def test_artifact_tampering(self):
        sync.write_plan(sync.make_plan(self.registry,self.academy),self.site)
        (self.site/"aipe.json").write_text("{}",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"drift"):
            sync.verify(self.site)

    def asset_case(self, name, content):
        (self.academy/"assets").mkdir(exist_ok=True)
        (self.academy/"assets"/name).write_text(content,encoding="utf-8")
        body=f"# Lesson\n\n[Download](../assets/{name})\n"
        (self.academy/"curriculum/lesson.md").write_text(body,encoding="utf-8")
        self.lesson["sha256"]=hashlib.sha256(body.encode()).hexdigest()
        self.save_catalogue()

    def test_imported_markdown_asset_cannot_execute_jekyll(self):
        self.asset_case("payload.md","---\nlayout: default\n---\n{% include secret.html %}")
        with self.assertRaisesRegex(ValueError,"asset type"):
            sync.make_plan(self.registry,self.academy)

    def test_frontmatter_rejected_even_in_downloads(self):
        self.asset_case("payload.txt","---\nlayout: default\n---\ntext")
        with self.assertRaisesRegex(ValueError,"template"):
            sync.make_plan(self.registry,self.academy)

    def test_svg_active_content_rejected(self):
        self.asset_case("payload.svg",'<svg onload="alert(1)"></svg>')
        with self.assertRaisesRegex(ValueError,"Active SVG"):
            sync.make_plan(self.registry,self.academy)

    def test_output_escape(self):
        with self.assertRaises(ValueError):
            sync.write_plan({"../outside":b"x"},self.site)

    def test_retired_page_cannot_silently_survive_build(self):
        plan=sync.make_plan(self.registry,self.academy)
        lock=json.loads(plan[sync.LOCK])
        lock["artifacts"]["academy/retired.md"]="0"*64
        with self.assertRaisesRegex(ValueError,"artifact set"):
            sync.verify_plan_set(plan,lock)


class SyncV2Tests(unittest.TestCase):
    """Academy catalogue schema 0.2.0: knowledge graph, academic references, translations, labs."""

    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.base=Path(self.temp.name)
        self.registry=self.base/"registry"
        self.academy=self.base/"academy"
        self.site=self.base/"site"
        for root in (self.registry,self.academy):
            (root/"generated").mkdir(parents=True)
        (self.academy/"curriculum").mkdir()
        (self.academy/"labs").mkdir()
        (self.site/"_data").mkdir(parents=True)
        (self.registry/"generated/aipe.json").write_text(json.dumps({"schema_version":"0.1.0","capabilities":[{"id":"aipe.core"}]}),encoding="utf-8")
        (self.registry/"generated/aipe.md").write_text("# Registry\n",encoding="utf-8")
        (self.academy/"labs/dc.py").write_text("print('lab')\n",encoding="utf-8")
        self.en_body="# DC circuits\n\nOriginal lesson. See https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/ and [the lab](../labs/dc.py).\n"
        self.zh_body="# 直流电路\n\n原创课程。\n"
        (self.academy/"curriculum/dc.md").write_text(self.en_body,encoding="utf-8")
        (self.academy/"curriculum/dc.zh-CN.md").write_text(self.zh_body,encoding="utf-8")
        common={"domain":"foundations","track":"circuits","module":"f.dc-circuits","covers":["f.quantities"],"level":"beginner","type":"lesson","status":"available","prerequisites":[],"next":[],"estimated_time":60,"format":"aipe-lesson-v2","translation_status":"original"}
        self.en={**common,"slug":"dc","concept":"dc","url":"/academy/foundations/dc/","source":"curriculum/dc.md","sha256":hashlib.sha256(self.en_body.encode()).hexdigest(),"title":"DC circuits","language":"en","labs":["labs/dc.py"],"academic_references":["mit-6-002-2007"],"translations":{"en":"dc","zh-CN":"dc-zh"}}
        self.zh={**common,"slug":"dc-zh","concept":"dc","url":"/academy/foundations/dc-zh/","source":"curriculum/dc.zh-CN.md","sha256":hashlib.sha256(self.zh_body.encode()).hexdigest(),"title":"直流电路","language":"zh-CN","labs":[],"academic_references":[],"translations":{"en":"dc","zh-CN":"dc-zh"}}
        self.graph={"schema_version":"0.2.0","domains":[{"id":"foundations","order":1,"title":{"en":"Foundations","zh":"基础"},"summary":{"en":"s","zh":"s"},"color":"#c79522","tracks":["circuits"]}],
                    "tracks":[{"id":"circuits","domain":"foundations","order":1,"title":{"en":"Circuits","zh":"电路"},"summary":{"en":"s","zh":"s"},"modules":["f.quantities","f.dc-circuits"]}],
                    "modules":[{"id":"f.quantities","domain":"foundations","track":"circuits","title":{"en":"Quantities","zh":"数量"},"summary":{"en":"q","zh":"q"},"requires":[],"related":[],"lessons":["dc","dc-zh"],"status":"available","academic_references":[]},
                               {"id":"f.dc-circuits","domain":"foundations","track":"circuits","title":{"en":"DC circuits","zh":"直流电路"},"summary":{"en":"d","zh":"d"},"requires":["f.quantities"],"related":[],"lessons":["dc","dc-zh"],"status":"available","academic_references":[{"id":"mit-6-002-2007","coverage":"core"}]}],
                    "learning_paths":[],"lesson_count":2}
        self.references={"schema_version":"0.2.0","relationship":"baseline","license_note":"CC BY-NC-SA 4.0 at MIT","courses":[{"id":"mit-6-002-2007","course_number":"6.002","title":"Circuits and Electronics","term":"Spring 2007","url":"https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/","primary_domain":"foundations","secondary_domains":[],"academic_level":"undergraduate","priority":"core","resource_status":"verified","verified_on":"2026-10-20","instructors":["Prof. Anant Agarwal"],"level":["Undergraduate"],"learning_resource_types":[],"key_resources":[],"topics":["circuits"],"mapped_modules":[{"module":"f.dc-circuits","coverage":"core"}],"coverage_notes":"","gaps":[],"access_limitations":[],"lessons":["dc"]}]}
        (self.site/"_data/knowledge_graph_resources.yml").write_text("f.dc-circuits:\n- url: /hub/\n  localised: true\n  label: {en: Hub, zh: Hub}\n",encoding="utf-8")
        self.save()

    def save(self):
        (self.academy/"generated/lessons.json").write_text(json.dumps({"schema_version":"0.2.0","lessons":[self.en,self.zh]},ensure_ascii=False),encoding="utf-8")
        (self.academy/"generated/knowledge-graph.json").write_text(json.dumps(self.graph,ensure_ascii=False),encoding="utf-8")
        (self.academy/"generated/academic-references.json").write_text(json.dumps(self.references,ensure_ascii=False),encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def plan(self):
        return sync.make_plan(self.registry,self.academy,self.site)

    def test_lesson_pages_carry_v2_metadata_and_translations(self):
        plan=self.plan()
        page=plan["academy/dc.md"].decode("utf-8")
        for needle in ("module: f.dc-circuits","concept: dc","lesson_format: aipe-lesson-v2","- mit-6-002-2007","canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/dc.md","- labs/dc.py","- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/dc.py","zh: /academy/foundations/dc-zh/","zh_url: /academy/foundations/dc-zh/"):
            self.assertIn(needle,page)
        self.assertIn("[the lab](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/dc.py)",page)
        zh=plan["academy/dc-zh.md"].decode("utf-8")
        self.assertIn("lang: zh",zh)
        self.assertIn("en_url: /academy/foundations/dc/",zh)

    def test_graph_and_reference_data_are_generated(self):
        plan=self.plan()
        self.assertIn(sync.GRAPH_OUT,plan)
        self.assertIn(sync.REFERENCES_OUT,plan)
        self.assertIn(sync.ACADEMY_GRAPH_OUT,plan)
        graph=yaml.safe_load(plan[sync.GRAPH_OUT].decode("utf-8"))
        node={n["id"]:n for n in graph["nodes"]}["f.dc-circuits"]
        self.assertEqual(node["subject"],"foundations")
        self.assertEqual(node["requires"],["f.quantities"])
        self.assertEqual(node["lessons"],["/academy/foundations/dc/","/academy/foundations/dc-zh/"])
        self.assertEqual(node["resources"][0]["url"],"/hub/")
        self.assertEqual(node["title"],{"en":"DC circuits","zh":"直流电路"})
        self.assertEqual(json.loads(plan[sync.REFERENCES_OUT]),self.references)
        lock=json.loads(plan[sync.LOCK])
        self.assertEqual(lock["sources"]["academy"]["catalogue_schema"],"0.2.0")
        self.assertIn("graph_sha256",lock["sources"]["academy"])
        sync.write_plan(plan,self.site)
        self.assertEqual(sync.verify(self.site),len(plan)-1)

    def test_lesson_figure_gets_its_narrow_edition_when_one_exists(self):
        """A figure on a line of its own becomes a figure card. Its narrow edition is copied and offered to
        screens under 600 px when the file exists, and left out when it does not."""
        figures=self.academy/"assets/figs"; figures.mkdir(parents=True)
        for name in ("a.svg","a.narrow.svg","b.svg"):
            (figures/name).write_text("<svg xmlns='http://www.w3.org/2000/svg'><title>t</title></svg>",encoding="utf-8")
        body=self.en_body+"\n![Curve \"a\" & b](../assets/figs/a.svg)\n\n![Wide only](../assets/figs/b.svg)\n"
        (self.academy/"curriculum/dc.md").write_text(body,encoding="utf-8")
        self.en["sha256"]=hashlib.sha256(body.encode()).hexdigest()
        self.save()
        plan=self.plan()
        page=plan["academy/dc.md"].decode()
        self.assertIn("assets/academy/figs/a.narrow.svg",plan)
        self.assertNotIn("assets/academy/figs/b.narrow.svg",plan)
        self.assertIn('<source media="(max-width: 600px)" srcset="/assets/academy/figs/a.narrow.svg"><img src="/assets/academy/figs/a.svg" alt="Curve &quot;a&quot; &amp; b"',page)
        self.assertIn('<picture><img src="/assets/academy/figs/b.svg" alt="Wide only"',page)

    def interactive_fixture(self, change=None, frame_root='viewBox="0 0 720 300" width="720" height="300"'):
        figures=self.academy/"assets/figs"; figures.mkdir(parents=True,exist_ok=True)
        svg=lambda root,mark: f"<svg xmlns='http://www.w3.org/2000/svg' {root}><title>t</title><desc>{mark}</desc></svg>"
        for stem,mark in (("k","one"),("k.f02","two")):
            (figures/f"{stem}.svg").write_text(svg(frame_root if stem=="k.f02" else 'viewBox="0 0 720 300" width="720" height="300"',mark),encoding="utf-8")
            (figures/f"{stem}.narrow.svg").write_text(svg('viewBox="0 0 440 300" width="290" height="198"',mark),encoding="utf-8")
        text=lambda v: {"en":v}
        manifest={"schema_version":"1.0","figure":"k","languages":["en"],
                  "parameter":{"id":"gain","kind":"range","label":text("Gain")},"default":0,
                  "steps":[{"frame":"k","number":1,"value":text("1"),"alt":text("Low gain."),"readouts":[{"label":text("Out"),"value":text("1 V")}]},
                           {"frame":"k.f02","number":2,"value":text("2"),"alt":text("High gain."),"readouts":[{"label":text("Out"),"value":text("2 V")}]}]}
        if change: change(manifest)
        (figures/"k.interactive.json").write_text(json.dumps(manifest),encoding="utf-8")
        body=self.en_body+"\n![Gain](../assets/figs/k.svg)\n"
        (self.academy/"curriculum/dc.md").write_text(body,encoding="utf-8")
        self.en["sha256"]=hashlib.sha256(body.encode()).hexdigest()
        self.save()
        return manifest

    def test_interactive_figure_is_copied_and_written_into_the_page_only_when_it_passes(self):
        """A figure with <figure>.interactive.json beside it gets its manifest and every frame copied, and the
        steps written into the page for the viewer, in the page's language and as text. A manifest or a frame
        that fails a check leaves the plain figure: nothing of the interactive set is copied."""
        manifest=self.interactive_fixture()
        plan=self.plan(); page=plan["academy/dc.md"].decode()
        for name in ("k.svg","k.narrow.svg","k.f02.svg","k.f02.narrow.svg","k.interactive.json"):
            self.assertIn("assets/academy/figs/"+name,plan)
        self.assertEqual(json.loads(plan["assets/academy/figs/k.interactive.json"]),manifest)
        import html,re
        data=json.loads(html.unescape(re.search(r'data-interactive="([^"]*)"',page)[1]))
        self.assertEqual(data,{"version":"1.0","figure":"k","id":"gain","kind":"range","label":"Gain","default":0,
                               "steps":[{"frame":"k","value":"1","alt":"Low gain.","readouts":[["Out","1 V"]]},
                                        {"frame":"k.f02","value":"2","alt":"High gain.","readouts":[["Out","2 V"]]}]})
        faults={
            "unknown version": lambda m: m.update(schema_version="2.0"),
            "markup in a text": lambda m: m["steps"][1]["alt"].update(en="<b>High</b>"),
            "wrong frame name": lambda m: m["steps"][1].update(frame="k.f03"),
            "descending range": lambda m: m["steps"][1].update(number=0),
            "unequal read-outs": lambda m: m["steps"][1].update(readouts=[]),
            "default outside the steps": lambda m: m.update(default=5),
            "extra field": lambda m: m.update(script="x"),
            "language the figure lacks": lambda m: m.update(languages=["en","zh-CN"]),
        }
        for name,change in faults.items():
            self.interactive_fixture(change)
            plan=self.plan(); page=plan["academy/dc.md"].decode()
            self.assertNotIn("data-interactive",page,name)
            self.assertNotIn("assets/academy/figs/k.f02.svg",plan,name)
            self.assertIn('<img src="/assets/academy/figs/k.svg" alt="Gain"',page,name)
        self.interactive_fixture(frame_root='viewBox="0 0 720 340" width="720" height="340"')   # another canvas
        self.assertNotIn("data-interactive",self.plan()["academy/dc.md"].decode())

    def test_folded_answers_and_formulas_are_made_renderable(self):
        """kramdown does not parse inside an HTML block and reads a bare bar in a formula as a table mark. The
        sync marks <details> for Markdown and writes the bar as \\vert, and leaves the source untouched."""
        body=self.en_body+"\n1. Sum: $$\\hat U = |E + j\\omega L|$$ and a norm $$\\|x\\|$$.\n\n<details><summary>Answers</summary>\n\n1. $$s_a = 1$$\n\n</details>\n"
        (self.academy/"curriculum/dc.md").write_text(body,encoding="utf-8")
        self.en["sha256"]=hashlib.sha256(body.encode()).hexdigest()
        self.save()
        page=self.plan()["academy/dc.md"].decode()
        self.assertIn('<details markdown="1"><summary>Answers</summary>',page)
        self.assertIn("$$\\hat U = \\vert E + j\\omega L\\vert $$",page)
        self.assertIn("$$\\|x\\|$$",page)
        self.assertEqual((self.academy/"curriculum/dc.md").read_text(encoding="utf-8"),body)

    def test_picture_first_lesson_keeps_only_its_position_line(self):
        for language,line,expected in (("en","> Module: `pe.inverters` · Three-phase inverter and modulation, lesson 2 of 5 · Level: undergraduate · Suggested time: 40 minutes · Lab: `labs/x.py`",
                                        '<p class="academy-lesson-position">Lesson 2 of 5 · Three-phase inverter and modulation</p>'),
                                       ("zh","> 模块：`pe.inverters` · 三相逆变器与调制，第 2 课（共 5 课）· 难度：本科 · 建议用时：40 分钟",
                                        '<p class="academy-lesson-position">第 2 课（共 5 课）· 三相逆变器与调制</p>')):
            self.assertEqual(sync.LESSON_HEADER.sub(sync.lesson_position,line+"\n\nText.",count=1),expected+"\n\nText.",language)

    def test_unknown_overlay_topic_rejected(self):
        (self.site/"_data/knowledge_graph_resources.yml").write_text("pe.unicorn:\n- url: /hub/\n  label: {en: x, zh: x}\n",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"unknown topic"):
            self.plan()

    def test_unknown_academic_reference_rejected(self):
        self.en["academic_references"]=["mit-0-000-1999"]
        self.save()
        with self.assertRaisesRegex(ValueError,"unknown academic reference"):
            self.plan()

    def test_missing_lab_rejected(self):
        self.en["labs"]=["labs/missing.py"]
        self.save()
        with self.assertRaisesRegex(ValueError,"lab script"):
            self.plan()

    def test_schema_mismatch_between_generated_files_rejected(self):
        self.graph["schema_version"]="0.1.0"
        self.save()
        with self.assertRaisesRegex(ValueError,"schema version"):
            self.plan()


LLMS = """# AIPE Labs

> Summary line.

## Find by task

| Task | Capability | Usual next step |
| --- | --- | --- |
| *No task declared.* A thing ... | [`aipe.b`](capabilities/aipe.b.md) |  |
| Do a \\| b | [`aipe.core`](capabilities/aipe.core.md) | `aipe.b` |

## How to start

Legend line.

| Capability | Install | Self-test | First command | Status |
| --- | --- | --- | --- | --- |
| [`aipe.b`](capabilities/aipe.b.md) `v0.2.0` |  |  |  | missing: install, self_test |
| [`aipe.core`](capabilities/aipe.core.md) `v0.2.3` | `pip install x` | `x self-test` | `x run` | verified 2026-12-09 |

## Optional

- [Full index](aipe.md) and [manifests](aipe.json), [stages](graduation.json).
"""


class TaskIndexTests(unittest.TestCase):
    """Registry 0.3: llms.txt, its capability cards and the data behind /start/."""

    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.base=Path(self.temp.name)
        self.registry, self.academy = self.base/"registry", self.base/"academy"
        (self.registry/"generated/capabilities").mkdir(parents=True)
        (self.academy/"generated").mkdir(parents=True)
        (self.academy/"curriculum").mkdir()
        body="# L\n\nText.\n"
        (self.academy/"curriculum/l.md").write_text(body,encoding="utf-8")
        lesson={"slug":"l","domain":"foundations","url":"/academy/foundations/l/","source":"curriculum/l.md","sha256":hashlib.sha256(body.encode()).hexdigest(),"title":"L","prerequisites":[],"next":[],"language":"en","status":"available","type":"lesson","estimated_time":5}
        (self.academy/"generated/lessons.json").write_text(json.dumps({"schema_version":"0.1.0","lessons":[lesson]}),encoding="utf-8")
        generated=self.registry/"generated"
        (generated/"aipe.json").write_text(json.dumps({"schema_version":"0.1.0","capabilities":[{"id":"aipe.b","name":"B"},{"id":"aipe.core","name":"Core"}]}),encoding="utf-8")
        (generated/"aipe.md").write_text("# Registry\n",encoding="utf-8")
        (generated/"graduation.json").write_text("{}",encoding="utf-8")
        (generated/"llms.txt").write_text(LLMS,encoding="utf-8")
        for ident in ("aipe.b","aipe.core"):
            (generated/"capabilities"/f"{ident}.md").write_text(f"# {ident}\n",encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def plan(self):
        return sync.make_plan(self.registry,self.academy,self.base/"site")

    def test_index_and_cards_are_served_unchanged(self):
        plan=self.plan()
        self.assertEqual(plan["llms.txt"],LLMS.encode())
        self.assertEqual(plan["capabilities/aipe.core.md"],b"# aipe.core\n")
        self.assertIn("graduation.json",plan)
        sync.write_plan(plan,self.base/"site")
        self.assertEqual(sync.verify(self.base/"site"),len(plan)-1)

    def test_tables_become_data_without_additions(self):
        data=json.loads(self.plan()["_data/registry_start.json"])
        self.assertEqual(data["tasks"],[
            {"task":"A thing ...","declared":False,"capability":"aipe.b","name":"B","next":[]},
            {"task":"Do a | b","declared":True,"capability":"aipe.core","name":"Core","next":[{"id":"aipe.b","name":"B"}]}])
        self.assertEqual(data["start"][0],{"capability":"aipe.b","name":"B","release":"v0.2.0","install":"","self_test":"","first_command":"","status":"missing: install, self_test","verified":None})
        self.assertEqual((data["start"][1]["install"],data["start"][1]["status"],data["start"][1]["verified"]),("pip install x","verified 2026-12-09","2026-12-09"))
        self.assertEqual((data["verified_dates"],data["legend"],data["summary"]),(["2026-12-09"],"Legend line.","Summary line."))

    def test_a_note_after_the_verified_date_keeps_the_row_verified(self):
        """The Registry may append a note to a start row's status ("; data rights: see card"). The row is still
        verified on that date and the status is shown as the Registry wrote it."""
        path=self.registry/"generated/llms.txt"
        path.write_text(path.read_text(encoding="utf-8").replace("| verified 2026-12-09 |","| verified 2026-12-09; data rights: see card |"),encoding="utf-8")
        row=json.loads(self.plan()["_data/registry_start.json"])["start"][1]
        self.assertEqual((row["status"],row["verified"]),("verified 2026-12-09; data rights: see card","2026-12-09"))

    def test_flow_diagram_is_served_unchanged_and_must_be_static(self):
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><title>t</title><rect width="10" height="10"/></svg>\n'
        (self.registry/"generated/flow.svg").write_text(svg,encoding="utf-8")
        plan=self.plan()
        self.assertEqual(plan["flow.svg"],svg.encode())
        sync.write_plan(plan,self.base/"site")
        self.assertEqual(sync.verify(self.base/"site"),len(plan)-1)
        for active in ('<svg onload="x()"></svg>','<svg><script>x()</script></svg>','<svg><image href="https://example.com/a.png"/></svg>','<p>not an image</p>'):
            (self.registry/"generated/flow.svg").write_text(active,encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"not a static SVG"):
                self.plan()

    def test_link_to_a_file_that_is_not_served_is_rejected(self):
        (self.registry/"generated/capabilities/aipe.b.md").unlink()
        with self.assertRaisesRegex(ValueError,"would not serve"):
            self.plan()

    def test_unknown_layout_is_an_error_not_a_guess(self):
        (self.registry/"generated/llms.txt").write_text(LLMS.replace("| Task | Capability | Usual next step |","| Task | Capability |"),encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"expected the table"):
            self.plan()

    def test_card_that_jekyll_would_process_is_rejected(self):
        (self.registry/"generated/capabilities/aipe.b.md").write_text("---\nlayout: x\n---\n",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"processed by Jekyll"):
            self.plan()

    def test_sync_refuses_a_checkout_that_is_not_the_pin(self):
        (self.base/"site/_data").mkdir(parents=True)
        (self.base/"site/_data/registry_pin.yml").write_text("registry: {repository: AIPE-Labs/AIPE-Registry, tag: v9.9.9, commit: "+"a"*40+"}\n",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"pins v9.9.9"):
            sync.check_pin(self.registry,self.base/"site")


class PinnedRegistry(unittest.TestCase):
    """The committed site: one pin, and everything Registry-derived agrees with it."""

    def test_lock_records_the_pinned_release(self):
        pin=sync.registry_pin(ROOT)
        lock=json.loads((ROOT/"_data/ecosystem-lock.json").read_text(encoding="utf-8"))["sources"]["registry"]
        self.assertEqual((lock["tag"],lock["revision"],lock["checkout_repository"],lock["dirty"]),(pin["tag"],pin["commit"],pin["repository"],False))

    def test_every_sketcher_example_passed_the_read_back(self):
        """The project page says so of all of them, beside one number."""
        import yaml
        values=yaml.safe_load((ROOT/"_data/project_figures.yml").read_text(encoding="utf-8"))["pfig-sketcher-readback"]["values"]
        self.assertEqual(values["examples"],values["examples_read_back"])
        self.assertEqual(values["examples"],sum(values["examples_by_kind"].values()))
        self.assertEqual(values["kinds_of_drawing"],len(values["examples_by_kind"]))

    def test_start_status_cell_is_one_of_the_three_agreed_forms(self):
        names={"aipe.b":"B","aipe.core":"Core"}
        def read(cell):
            return sync.parse_llms(LLMS.replace("verified 2026-12-09",cell),names)["start"][1]
        for cell,date in (("verified 2026-12-09","2026-12-09"),("not verified",None),("missing: self_test",None),("missing: install, self_test",None)):
            for note in ("","; data rights: see card"):
                row=read(cell+note)
                self.assertEqual((row["status"],row["verified"]),(cell+note,date))
        for cell in ("","verified","verified 9 December","Verified 2026-12-09","unverified","missing:","missing: install self_test",
                     "verified 2026-12-09 data rights","verified 2026-12-09;","verified 2026-12-09; a; b","failed 2026-12-09"):
            with self.subTest(cell=cell),self.assertRaisesRegex(ValueError,"aipe.core: unknown Status"):
                read(cell)

    def test_start_data_is_exactly_what_llms_txt_says(self):
        names={c["id"]:c["name"] for c in json.loads((ROOT/"aipe.json").read_text(encoding="utf-8"))["capabilities"]}
        text=(ROOT/"llms.txt").read_text(encoding="utf-8")
        data=json.loads((ROOT/"_data/registry_start.json").read_text(encoding="utf-8"))
        self.assertEqual(data,sync.parse_llms(text,names))
        self.assertEqual(len(data["tasks"]),text.split("## How to start")[0].count("](capabilities/"))
        for row in data["start"]:
            self.assertEqual(not (row["install"] and row["self_test"]),row["status"].startswith("missing: "),row)

    def test_every_link_in_llms_txt_is_a_served_file(self):
        import re
        links=[l for l in re.findall(r"\]\(([^)\s]+)\)",(ROOT/"llms.txt").read_text(encoding="utf-8")) if not l.startswith("https://")]
        self.assertTrue(links)
        for link in links:
            self.assertTrue((ROOT/link).is_file(),link)
        self.assertEqual({l for l in links if l.startswith("capabilities/")},{f"capabilities/{p.name}" for p in (ROOT/"capabilities").glob("*.md")})

    def test_release_links_follow_the_pinned_releases(self):
        """A hand-written link to a path at a release tag of a Registry repository names the release the Registry
        pins, so a pin move that leaves one behind fails here. The DAB page records the October 2026 run and says
        which releases it was checked against; it is the one exception."""
        import re
        stages=json.loads((ROOT/"graduation.json").read_text(encoding="utf-8"))["capabilities"]
        pinned={v["repository"].removeprefix("https://github.com/"):v["release"] for v in stages.values() if v.get("release")}
        checked=0
        for path in [ROOT/"_data/hub.yml",ROOT/"_data/agents.yml",*ROOT.glob("database/**/*.md"),*ROOT.glob("zh/database/**/*.md"),
                     *ROOT.glob("resources/**/*.md"),*ROOT.glob("zh/resources/**/*.md"),*ROOT.glob("hub/*.md"),*ROOT.glob("zh/hub/*.md"),*ROOT.glob("*.md")]:
            if path.name=="dab.md" or path.name in {"aipe.md","README.md"}:
                continue
            for repo,tag in re.findall(r"github\.com/([\w.-]+/[\w.-]+)/(?:tree|blob)/(v\d[\w.]*)/",path.read_text(encoding="utf-8")):
                if repo in pinned:
                    checked+=1
                    self.assertEqual(tag,pinned[repo],f"{path.relative_to(ROOT)} links {repo} at {tag}")
        self.assertGreater(checked,10)

    def test_device_database_counts_follow_the_pinned_release(self):
        """The device data pages take every count from _data/semiconductor_database.yml. That file names the
        release its numbers were read from; when the Registry pins another release this fails until the numbers
        are read again. The counts must agree with each other, with what the synced capability card states,
        and with the hub card, and the pages must not type a count into prose."""
        import re,yaml
        db=yaml.safe_load((ROOT/"_data/semiconductor_database.yml").read_text(encoding="utf-8"))
        stages=json.loads((ROOT/"graduation.json").read_text(encoding="utf-8"))["capabilities"]
        self.assertEqual(db["release"],stages["aipe.semiconductor-database"]["release"])
        ds=db["datasheet"]; lists=ds["partlists"]
        self.assertEqual(db["canonical"]["total"],db["canonical"]["discrete"]+db["canonical"]["modules"])
        self.assertEqual(ds["total"],sum(m["records"] for m in ds["makers"]))
        self.assertEqual(ds["total"],ds["machine_transcribed"]+ds["sample_checked"]+ds["reviewed_by_person"])
        self.assertEqual(ds["total"],ds["sic_mosfet_discrete"]+ds["sic_mosfet_module"]+ds["igbt_discrete"]
                         +ds["igbt_module"]+ds["si_mosfet"]+ds["diode"]+ds["gan"])
        self.assertEqual(ds["reviewed_by_person"],0)
        self.assertEqual(lists["listed"],lists["selected"]+sum(v for k,v in lists.items() if k.startswith("left_out_")))
        card=(ROOT/"capabilities/aipe.semiconductor-database.md").read_text(encoding="utf-8")
        for line in db["registry_limitations"]:
            self.assertIn(line,card)
        self.assertIn(f"({ds['total']} records on {db['released']}",card)
        data_lines=re.findall(r"^Data: (.*) \[basis\]\((.*)\)$",card,flags=re.M)
        self.assertTrue(data_lines)
        self.assertEqual([text for text,_ in data_lines],db["data_rights"])
        self.assertEqual({url for _,url in data_lines},{db["data_rights_basis"]})
        self.assertIn(f"({ds['sample_checked']} records sample_checked)",card)
        self.assertIn("no person has reviewed any record",card)
        hub=yaml.safe_load((ROOT/"_data/hub.yml").read_text(encoding="utf-8"))
        item=next(a for a in hub["artifacts"] if a.get("registry")=="aipe.semiconductor-database")
        en=item["card"]["summary"]["en"]; zh=item["card"]["summary"]["zh"]
        self.assertEqual([int(n) for n in re.findall(r"\d+",en)],
                         [db["canonical"]["total"],db["canonical"]["discrete"],db["canonical"]["modules"],
                          ds["total"],len(ds["makers"]),ds["sample_checked"]])
        self.assertEqual(sorted(re.findall(r"\d+",en)),sorted(re.findall(r"\d+",zh)))
        for text in (en,zh):
            self.assertRegex(text,"no person has reviewed|没有任何一条经过人工审核")
            self.assertRegex(text,"no consent was obtained|没有取得同意")
        for name in ("database/transistors/index.md","zh/database/transistors/index.md",
                     "resources/database/index.md","zh/resources/database/index.md"):
            page=(ROOT/name).read_text(encoding="utf-8")
            prose=re.sub(r"\{\{.*?\}\}|\{%.*?%\}","",page,flags=re.S)
            for n in (db["canonical"]["total"],ds["total"],ds["sic_mosfet_discrete"],ds["sample_checked"],
                      ds["machine_transcribed"],lists["listed"],lists["selected"],db["register"]["makers"]):
                self.assertNotRegex(prose,rf"(?<![\d.]){n}(?![\d.])",f"{name} types the count {n} into prose")
        for name in ("database/transistors/index.md","zh/database/transistors/index.md"):
            page=(ROOT/name).read_text(encoding="utf-8")
            self.assertIn("db.registry_limitations",page)
            self.assertIn("db.data_rights",page)
            self.assertNotRegex(page,"differences? (were|was) resolved|复核过")
            self.assertRegex(page,"no consent was obtained|没有取得同意")
            self.assertRegex(page,"No person has reviewed any record|没有任何一条记录经过人工审核")

    def test_database_counts_on_the_site_equal_the_counted_records(self):
        """The counts of the two databases are written in several places (the data file of the device page, the
        hub cards, the folded record of the magnetics page). Each must equal what the figure scripts counted from
        the pinned releases, so a pin move that changes a count fails here until every place is updated."""
        import yaml
        figures=yaml.safe_load((ROOT/"_data/project_figures.yml").read_text(encoding="utf-8"))
        semi=figures["pfig-semidb-makers"]["values"]
        db=yaml.safe_load((ROOT/"_data/semiconductor_database.yml").read_text(encoding="utf-8"))
        self.assertEqual(db["canonical"],{"total":semi["model_records"],"discrete":semi["model_discrete"],"modules":semi["model_modules"]})
        self.assertEqual(db["candidates"],semi["candidate_records"])
        for key,value in (("total",semi["datasheet_records"]),("machine_transcribed",semi["machine_transcribed"]),
                          ("sample_checked",semi["sample_checked"]),("reviewed_by_person",semi["reviewed_by_person"])):
            self.assertEqual(db["datasheet"][key],value,key)
        self.assertEqual(db["datasheet"]["makers"],semi["makers"])
        self.assertEqual((db["register"]["makers"],db["register"]["placeholders"]),(semi["register_makers"],semi["placeholder_makers"]))
        self.assertEqual(semi["reviewed_by_person"],0)
        self.assertEqual(semi["laboratory_measurements"],0)
        buck=figures["pthumb-pcb-design-workflow"]["values"]     # the workflow card says "no connection left open"
        self.assertEqual((buck["boards"],buck["open_connections_total"],buck["drc_findings_total"]),(2,0,0))
        mag=figures["pfig-magdb-licences"]["values"]
        hub=(ROOT/"_data/hub.yml").read_text(encoding="utf-8")
        for name in ("database/magnetics/index.md","zh/database/magnetics/index.md"):
            page=(ROOT/name).read_text(encoding="utf-8")
            for key in ("materials","cores","measurement_tables"):
                self.assertIn(f"{mag[key]:,}",page,f"{name}: {key}")
                self.assertIn(f"{mag[key]:,}",hub,f"hub card: {key}")

    def test_project_page_figures_follow_the_pinned_releases(self):
        """Every data figure of a project page records the capability and release it was made from. A pin move
        that leaves a figure behind fails here until tools/figures/<script>.py is run again at the new tag. A
        figure copied from a release's example output must still be the recorded file, byte for byte; a number
        on a project page must name a value that a record holds."""
        import hashlib,yaml
        stages=json.loads((ROOT/"graduation.json").read_text(encoding="utf-8"))["capabilities"]
        figures=yaml.safe_load((ROOT/"_data/project_figures.yml").read_text(encoding="utf-8"))
        self.assertGreater(len(figures),8)
        for name,rec in figures.items():
            stage=stages[rec["capability"]]
            if "release" in stage:
                self.assertEqual(rec["release"],stage["release"],f"{name} was made from {rec['release']}")
            else:   # no pinned release: the figure must come from the commit the Registry records
                self.assertIsNone(rec["release"],name)
                self.assertEqual(rec["commit"],stage["commit"],name)
            self.assertIn(rec["kind"],{"computed","released_output"},name)
            self.assertTrue((ROOT/rec["script"]).is_file(),name)
            self.assertRegex(rec["commit"],r"^[0-9a-f]{40}$",name)
            if "file" in rec:
                self.assertEqual(hashlib.sha256((ROOT/rec["file"]).read_bytes()).hexdigest(),rec["sha256"],name)
                if "narrow_file" in rec:
                    self.assertEqual(hashlib.sha256((ROOT/rec["narrow_file"]).read_bytes()).hexdigest(),rec["narrow_sha256"],name)
            elif (ROOT/"_includes"/f"{name}.html").is_file():
                include=(ROOT/"_includes"/f"{name}.html").read_text(encoding="utf-8")
                self.assertIn(rec["release"] or rec["commit"][:7],include,name)
        projects=yaml.safe_load((ROOT/"_data/projects.yml").read_text(encoding="utf-8"))
        for key,project in projects.items():
            self.assertIn(project["registry"],stages,key)
            self.assertLessEqual(len(project["limits"]),4,key)
            self.assertGreaterEqual(len(project["limits"]),1,key)
            numbers=list(project["numbers"])+list(project.get("case",{}).get("numbers",[]))
            for n in numbers:
                values=figures[n["figure"]]["values"]
                self.assertIn(n["key"],values,f"{key}: {n}")
                self.assertNotIn("value",n,f"{key}: a number is typed in instead of read from a record")
                if "of" in n:
                    self.assertIn(n["of"],values,key)
            for g in project.get("gallery",{}).get("items",[]):
                self.assertIn("file",figures[g["figure"]],key)
                self.assertGreater(len(g["alt"]["en"]),60,key)
            for lang in ("en","zh"):
                self.assertTrue(project["what"][lang],key)
        gates=figures["pfig-dab-gates"]["values"]
        self.assertEqual(gates["total"],len(gates["tasks"]))
        self.assertEqual(gates["executed"],sum(t["status"]=="completed" for t in gates["tasks"]))
        for board in figures["pfig-dab-boards"]["values"]["boards"]:
            self.assertGreater(board["open"],0,"the page says no board is clean")

    def test_no_served_registry_file_has_front_matter(self):
        for path in [ROOT/"llms.txt",*sorted((ROOT/"capabilities").glob("*.md"))]:
            self.assertFalse(path.read_text(encoding="utf-8").startswith("---"),path.name)


if __name__ == "__main__":
    unittest.main()
