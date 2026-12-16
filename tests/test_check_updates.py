import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))

import check_wikipedia_updates as c  # noqa: E402

SAMPLE_DIFF = {"compare": {"body": (
    '<tr><td class="diff-marker"></td><td class="diff-deletedline diff-side-deleted">'
    '<div>Old <del>pattern</del> text</div></td></tr>'
    '<tr><td class="diff-marker"></td><td class="diff-addedline diff-side-added">'
    '<div>New &amp; improved <ins>pattern</ins></div></td></tr>'
    '<tr><td class="diff-context"><div>unchanged</div></td></tr>'
)}}


class DiffParsingTests(unittest.TestCase):
    def test_added_and_removed_lines(self):
        with mock.patch.object(c, "api", return_value=SAMPLE_DIFF):
            added, removed = c.diff_lines(1, 2)
        self.assertEqual(added, ["New & improved pattern"])
        self.assertEqual(removed, ["Old pattern text"])

    def test_baseline_exists_and_covers_all_pages(self):
        state = c.load_state()
        self.assertIsNotNone(state)
        for page in c.PAGES:
            self.assertIn(page, state["pages"])


if __name__ == "__main__":
    unittest.main()
