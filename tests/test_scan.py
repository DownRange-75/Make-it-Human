import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import scan_ai_patterns as s  # noqa: E402

SCRIPT = os.path.join(ROOT, "scripts", "scan_ai_patterns.py")


def ids(text):
    hits, _, warnings = s.scan(text)
    return {h["id"] for h in hits} | {w[0] for w in warnings}


def fixture(name):
    with open(os.path.join(HERE, "fixtures", name), encoding="utf-8") as f:
        return f.read()


class FixtureTests(unittest.TestCase):
    def test_before_is_flagged(self):
        hits, _, _ = s.scan(fixture("before.txt"))
        found = {h["id"] for h in hits}
        for pid in ("C1", "C6", "C9", "L1", "L2", "U7"):
            self.assertIn(pid, found)

    def test_after_is_clean(self):
        hits, _, warnings = s.scan(fixture("after.txt"))
        self.assertEqual(hits, [])
        self.assertEqual(warnings, [])

    def test_wrapped_phrase_is_caught(self):
        hits, _, _ = s.scan("The studio faces several\nchallenges.")
        self.assertTrue(any(h["id"] == "C9" and h["line"] == 1 for h in hits))


class PatternTests(unittest.TestCase):
    def test_negative_parallelism(self):
        self.assertIn("L3", ids("It is not only fast but also cheap."))
        self.assertIn("L3", ids("A bridge rather than a replacement."))

    def test_chatbot_leftovers(self):
        self.assertIn("U1", ids("I hope this helps!"))
        self.assertIn("U6", ids("In conclusion, it works."))

    def test_hedges(self):
        self.assertIn("U2", ids("Based on available information, he was born in 1950."))
        self.assertIn("U2", ids("The claim should be treated as legend."))

    def test_placeholders_and_tracking(self):
        self.assertIn("U3", ids("Signed, [Your Name]"))
        self.assertIn("U3", ids("access-date=2025-XX-XX"))
        self.assertIn("R3", ids("https://x.org/a?utm_source=chatgpt.com"))

    def test_style_warnings(self):
        self.assertIn("S8", ids("It works — mostly."))
        self.assertIn("S5", ids("\U0001F680 Launch day"))
        self.assertIn("S3", ids("- **Speed:** fast\n- **Cost:** low\n"))
        self.assertIn("S1", ids("## The Future Of Indie Animation Studios\n"))

    def test_code_blocks_ignored(self):
        self.assertEqual(ids("```\nThis is crucial and pivotal.\n```\n"), set())

    def test_plain_text_is_clean(self):
        self.assertEqual(ids("The shop opened in 2019. It has three staff."), set())


class CliTests(unittest.TestCase):
    def run_cli(self, *args, stdin=None):
        return subprocess.run([sys.executable, SCRIPT, *args], input=stdin,
                              capture_output=True, text=True, encoding="utf-8")

    def test_exit_codes(self):
        self.assertEqual(self.run_cli("-", stdin="It has two rooms.").returncode, 0)
        self.assertEqual(self.run_cli("-", stdin="A pivotal, crucial tapestry.").returncode, 1)

    def test_json_output(self):
        import json
        out = self.run_cli("-", "--json", stdin="It serves as a hub.")
        data = json.loads(out.stdout)
        self.assertIn("hits", data)
        self.assertTrue(any(h["id"] == "L2" for h in data["hits"]))


if __name__ == "__main__":
    unittest.main()
