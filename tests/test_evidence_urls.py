import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_evidence_urls", ROOT/"tools/check_evidence_urls.py")
check_evidence_urls = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_evidence_urls)

TOPIC = """---
title: T
hardware_stage_link: https://example.org/open/plan.md
evidence:
  - kind: model
    link: https://example.org/open/model.py
  - kind: simulation
    link: https://example.org/private/run.csv
  - kind: analysis
    link: /hub/
  - kind: model
    link: http://example.org/plain
---
Body
"""


class EvidenceUrlTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root/"_explorations").mkdir()
        (self.root/"_explorations/topic.md").write_text(TOPIC, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_only_external_evidence_links_are_requested(self):
        urls = check_evidence_urls.evidence_urls(self.root)
        self.assertEqual(sorted(urls), ["http://example.org/plain", "https://example.org/open/model.py", "https://example.org/open/plan.md",
                                        "https://example.org/private/run.csv"])

    def test_a_link_the_public_cannot_open_refuses_the_topic(self):
        answers = {"https://example.org/open/model.py": 200, "https://example.org/open/plan.md": 200, "https://example.org/private/run.csv": 404}
        errors = check_evidence_urls.check(check_evidence_urls.evidence_urls(self.root), fetch=answers.get)
        self.assertEqual(len(errors), 2)
        self.assertTrue(any("private/run.csv is not publicly reachable (answer: 404)" in e for e in errors))
        self.assertTrue(any("not https" in e for e in errors))
        self.assertTrue(all("_explorations/topic.md" in e for e in errors))

    def test_a_link_that_never_answers_is_refused_after_retries(self):
        calls = []
        def fetch(url):
            calls.append(url)
            return 503
        errors = check_evidence_urls.check({"https://example.org/x": ["t"]}, fetch=fetch, attempts=3)
        self.assertEqual(len(calls), 3)
        self.assertEqual(len(errors), 1)

    def test_the_site_as_committed_has_no_closed_evidence_link(self):
        urls = check_evidence_urls.evidence_urls(ROOT)
        self.assertFalse([u for u in urls if u.startswith("http://")])


if __name__ == "__main__":
    unittest.main()
