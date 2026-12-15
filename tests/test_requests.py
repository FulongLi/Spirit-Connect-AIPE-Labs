"""The curated community request list (/community/, /community/requests.json).

The list is the pinned copy of generated/requests.json of AIPE-Labs/AIPE-Community. The site adds nothing to it,
serves it unchanged and never reads raw posts. The non-empty rendering is checked on a real build by
tools/check_community_fixture.py; these tests cover the pin, the copies and what the sync accepts.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sync_community as community  # noqa: E402

FIXTURE = ROOT / "tests/fixtures/community-requests.json"


class PinnedList(unittest.TestCase):
    def test_committed_copies_match_the_lock_and_the_pin(self):
        lock = community.verify(ROOT)
        pin = community.community_pin(ROOT)
        self.assertEqual((lock["source"]["repository"], lock["source"]["revision"]), (pin["repository"], pin["commit"]))
        self.assertEqual((ROOT / community.SERVED).read_bytes(), (ROOT / community.DATA).read_bytes())

    def test_served_file_is_a_static_file(self):
        self.assertFalse((ROOT / community.SERVED).read_text(encoding="utf-8").startswith("---"))

    def test_sync_refuses_a_checkout_that_is_not_the_pin(self):
        with self.assertRaisesRegex(ValueError, "pins"):
            community.check_pin(ROOT, ROOT)  # this repository is not the pinned commit of AIPE-Community

    def test_registry_named_by_the_list_is_the_one_the_site_pins(self):
        """Capability names on the page come from the site's Registry data; say so if the two pins drift apart."""
        listed = json.loads((ROOT / community.SERVED).read_text(encoding="utf-8")).get("registry", {})
        pinned = yaml.safe_load((ROOT / "_data/registry_pin.yml").read_text(encoding="utf-8"))["registry"]
        known = {c["id"] for c in json.loads((ROOT / "aipe.json").read_text(encoding="utf-8"))["capabilities"]}
        used = {i for e in json.loads((ROOT / community.SERVED).read_text(encoding="utf-8"))["requests"] for i in e["capabilities"]}
        self.assertTrue(used <= known or listed.get("tag") != pinned["tag"], sorted(used - known))


class Validation(unittest.TestCase):
    def setUp(self):
        self.document = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def check(self):
        return community.validate(json.dumps(self.document).encode())

    def test_fixture_is_accepted_and_covers_every_shape(self):
        entries = self.check()["requests"]
        self.assertEqual({e["status"] for e in entries}, {"released", "declined", "duplicate", "received"})
        self.assertTrue(any(not e["capabilities"] for e in entries))
        self.assertTrue(any(s["channel"] == "email" for e in entries for s in e["sources"]))

    def test_unknown_format_is_rejected(self):
        self.document["schema"] = "aipe.community/requests/2"
        with self.assertRaisesRegex(ValueError, "is not aipe.community/requests/1"):
            self.check()

    def test_field_that_could_name_a_person_is_rejected(self):
        self.document["requests"][0]["author"] = "someone"
        with self.assertRaisesRegex(ValueError, "does not know"):
            self.check()

    def test_address_in_text_is_rejected(self):
        self.document["requests"][0]["summary"] = "write to a@b.example"
        with self.assertRaisesRegex(ValueError, "contains an address"):
            self.check()

    def test_source_outside_the_community_discussions_is_rejected(self):
        self.document["requests"][0]["sources"][0]["url"] = "https://example.com/discussions/1"
        with self.assertRaisesRegex(ValueError, "not an AIPE-Community discussion"):
            self.check()

    def test_email_source_carries_a_date_only(self):
        self.document["requests"][0]["sources"][1]["from"] = "x"
        with self.assertRaisesRegex(ValueError, "unknown source"):
            self.check()

    def test_liquid_is_rejected(self):
        self.document["requests"][0]["title"] = "{{ site.email }}"
        with self.assertRaisesRegex(ValueError, "processed by Jekyll"):
            self.check()


class Page(unittest.TestCase):
    def test_pages_exist_in_both_languages(self):
        for path, url, lang in (("community/index.md", "/community/", None), ("zh/community/index.md", "/zh/community/", "zh")):
            meta = yaml.safe_load((ROOT / path).read_text(encoding="utf-8").split("---", 2)[1])
            self.assertEqual((meta["permalink"], meta.get("lang")), (url, lang))

    def test_page_shows_no_person_and_no_raw_post(self):
        include = (ROOT / "_includes/community-page.html").read_text(encoding="utf-8")
        for field in ("author", "login", "body", "comments", "upvote"):
            self.assertNotIn(f"entry.{field}", include)
        self.assertNotIn("inbox", include)

    def test_footer_links_the_page_in_both_languages(self):
        footer = (ROOT / "_includes/footer.html").read_text(encoding="utf-8")
        self.assertEqual(footer.count("'/community/'"), 1)
        i18n = yaml.safe_load((ROOT / "_data/i18n.yml").read_text(encoding="utf-8"))
        self.assertTrue(i18n["en"]["footer_community"] and i18n["zh"]["footer_community"])

    def test_fixture_is_not_deployed(self):
        config = yaml.safe_load((ROOT / "_config.yml").read_text(encoding="utf-8"))
        self.assertIn("tests", config["exclude"])
        self.assertNotIn("FIXTURE", (ROOT / community.SERVED).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
