"""python3 -m unittest discover -s scripts"""
import base64
import unittest
from pathlib import Path

import check_submission as c

MAIN = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")
GOOD = "- [Acme Coder](https://acme.example) - Terminal agent that edits files and runs tests."


def under(heading, *lines):
    return MAIN.replace(f"## {heading}\n", f"## {heading}\n" + "".join(line + "\n" for line in lines), 1)


def judge(after):
    return c.judge(MAIN, after, MAIN)


class Lines(unittest.TestCase):
    def test_good_entry_passes_in_every_category(self):
        for heading in c.CATEGORIES:
            self.assertIn(f"\n## {heading}\n", MAIN)
            self.assertEqual(judge(under(heading, GOOD)), [])

    def test_existing_lines_cannot_change(self):
        for after in (MAIN.replace("https://aider.chat", "https://evil.example", 1), MAIN.replace("- [Aider]", "- [Aider ]", 1),
                      MAIN[: len(MAIN) // 2], MAIN.replace("\n", "\r\n"), "", MAIN.replace("listed-light.svg", "x.svg", 1)):
            self.assertIn("existing lines", judge(after)[0])

    def test_nothing_or_too_much(self):
        self.assertIn("adds no entry", judge(MAIN)[0])
        self.assertIn("at most", judge(under("AI editors", *[GOOD] * 6))[0])

    def test_wrong_place(self):
        for heading in ("Guides", "Closed or winding down", "Contributing"):
            self.assertIn("categories", " ".join(judge(under(heading, GOOD))))
        self.assertIn("categories", " ".join(judge(GOOD + "\n" + MAIN)))

    def test_own_heading_does_not_count(self):
        self.assertTrue(judge(under("Guides", "## AI editors", GOOD)))

    def test_bad_entries(self):
        for line in (
            "<img src=https://evil.example/x.png>", "## New heading", "",
            GOOD.replace("https://acme.example", "javascript:alert(1)"), GOOD.replace("https:", "http:"),
            GOOD.replace("acme.example", "127.0.0.1"), GOOD.replace("acme.example", "user@acme.example"),
            GOOD.replace("acme.example", "acme.example?ref=1"), GOOD.replace("acme.example", "acme.example:8443"),
            GOOD.replace("edits", "<b>edits</b>"), GOOD.replace("edits", "[edits](https://evil.example)"),
            GOOD.replace("edits", "https://evil.example"), GOOD.replace("edits", "@someone"),
            GOOD.replace("edits", "ed\u200bits"), GOOD.replace("Acme", "Ac\u202eme"), GOOD.replace("Terminal", "Best terminal"),
            "- [Aider](https://acme.example) - Terminal agent that edits files.", "- [New](https://www.aider.chat/) - Terminal agent that edits files.",
        ):
            with self.subTest(line=line):
                self.assertTrue(judge(under("AI editors", line)))

    def test_messages_cannot_carry_commands(self):
        for error in judge(under("AI editors", "\r::add-mask::x`<b>%0A::error::")):
            self.assertNotRegex(error, r"[\r\n<>]|%0A")


class FakeApi:
    def __init__(self, files, head=MAIN, mode="100644"):
        self.files, self.head, self.mode, self.asked = files, head, mode, []

    def get(self, path):
        self.asked.append(path)
        if path.startswith("/pulls/"):
            return self.files
        if path.startswith("/compare/"):
            return {"merge_base_commit": {"sha": "base"}}
        if path.startswith("/git/trees/"):
            sha = path.rsplit("/", 1)[1]
            return {"tree": [{"path": c.README, "mode": self.mode if sha == "head" else "100644", "type": "blob", "size": 10, "sha": sha}]}
        text = self.head if path.endswith("/head") else MAIN
        return {"content": base64.b64encode(text.encode()).decode()}

    readme = c.GitHub.readme


def pull(head_repo="someone/fork", ref="main"):
    base = {"ref": ref, "sha": "base", "repo": {"default_branch": "main", "full_name": "codeai-sh/list"}}
    return {"number": 1, "base": base, "head": {"sha": "head", "repo": head_repo and {"full_name": head_repo}}}


README_ONLY = [{"filename": "README.md", "status": "modified"}]


class Pulls(unittest.TestCase):
    def test_good_submission(self):
        self.assertEqual(c.review(FakeApi(README_ONLY, under("AI editors", GOOD)), pull()), [])

    def test_fork_cannot_touch_other_files(self):
        for name in (".github/workflows/check-submission.yml", "scripts/check_submission.py", "badges/listed-dark.svg"):
            files = README_ONLY + [{"filename": name, "status": "modified"}]
            self.assertIn(name, c.review(FakeApi(files), pull())[0])

    def test_deleted_fork_counts_as_a_fork(self):
        self.assertTrue(c.review(FakeApi([{"filename": "LICENSE", "status": "modified"}]), pull(None)))

    def test_readme_must_stay_a_file(self):
        for status in ("removed", "renamed"):
            self.assertTrue(c.review(FakeApi([{"filename": "README.md", "status": status}]), pull()))
        with self.assertRaises(c.Refused):
            c.review(FakeApi(README_ONLY, mode="120000"), pull())

    def test_other_target_branch(self):
        with self.assertRaises(c.Refused):
            c.review(FakeApi(README_ONLY), pull(ref="other"))

    def test_maintainer_branch_is_not_judged(self):
        self.assertEqual(c.review(FakeApi([]), pull("codeai-sh/list")), [])


if __name__ == "__main__":
    unittest.main()
