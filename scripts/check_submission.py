#!/usr/bin/env python3
"""Check a pull request to the list.

Runs from main, never from the pull request. The pull request is only data: its
README.md is read through GitHub's API as text. Nothing from it is executed and no link in it is opened.

  GITHUB_TOKEN=... python3 -I scripts/check_submission.py --repo owner/name --pr 12 [--sha <commit>]

A pull request from a fork may only add entries to README.md. Branches in this repository belong to
maintainers and are not judged. Exit 0: fine. Exit 1: must not be merged.
"""
import argparse
import base64
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from urllib.parse import urlsplit

README = "README.md"
MAX_BYTES = 1_000_000
MAX_NEW = 5
CATEGORIES = {
    "Terminal agents", "AI editors", "IDE extensions", "Agent apps", "Cloud agents and app builders", "AI code review",
    "Hosting for AI apps", "Databases for AI apps", "Model APIs and local model runners", "AI agent frameworks",
    "LLM monitoring and evaluation tools", "AI testing tools", "AI documentation tools",
    "AI assistants", "AI research and search tools",
    "AI image generators", "AI video tools", "AI voice and music tools", "AI writing tools", "AI design and website tools",
    "AI meeting assistants", "AI automation tools", "AI productivity tools", "AI marketing and SEO tools",
    "AI data analysis tools", "AI customer support tools", "AI sales tools",
}
ENTRY = re.compile(r"- \[([^\[\]]{1,60})\]\(([^()\s]{1,200})\) - (.{10,200}\.)")
LISTED = re.compile(r"- \[([^\]]+)\]\(([^)\s]+)\)")
MARKUP = re.compile(r"[\[\]<>|*`\\]|://|\bwww\.|&#?\w+;|(?<!\w)_|_(?!\w)|(?<![\w/])@(?=\w)", re.I)
PRAISE = re.compile(r"\b(best|fastest|leading|ultimate|world-class|revolutionary)\b", re.I)


class Refused(Exception):
    """The pull request cannot be read as a submission at all."""


def clean(value, limit=120):
    """Text from a pull request, safe to print: one line, no control characters, no markup."""
    text = "".join(c if unicodedata.category(c)[0] != "C" else "?" for c in str(value))
    return text.replace("`", "'").replace("|", "/").replace("<", "(").replace(">", ")").replace("%", "%25")[:limit]


def hidden(text):
    return any(unicodedata.category(c)[0] == "C" or (unicodedata.category(c)[0] == "Z" and c != " ") for c in text)


def url_problem(value):
    if not value.isascii() or re.search(r"[\"'<>\[\]\\^`{|}]", value):
        return "is not a plain web address"
    try:
        parts = urlsplit(value)
        host, port = parts.hostname or "", parts.port
    except ValueError:
        return "is not a plain web address"
    if parts.scheme != "https" or port or "@" in parts.netloc:
        return "must start with https:// and have no port or sign-in"
    if not re.fullmatch(r"(?=.{4,253}$)([a-z0-9-]+\.)+[a-z]{2,}", host):
        return "must point to a public website"
    if "?" in value or "#" in value:
        return "must have no tracking or other parameters"
    return None


def same_url(value):
    return re.sub(r"^https?://(www\.)?", "", value.lower()).rstrip("/")


def added_lines(before, after):
    """(category, line) for each line added. None when an existing line was edited, moved or removed."""
    old, at, section, added = before.split("\n"), 0, None, []
    for line in after.split("\n"):
        if at < len(old) and line == old[at]:
            at += 1
            if line.startswith("## "):
                section = line[3:].strip()
        else:
            added.append((section, line))
    return added if at == len(old) else None


def judge(before, after, now):
    """What is wrong with a fork's README. `now` is main today, which may be ahead of `before`."""
    added = added_lines(before, after)
    if added is None:
        return ["this changes, moves or removes existing lines; to correct a listing, please open an issue"]
    if not added:
        return ["this adds no entry"]
    if len(added) > MAX_NEW:
        return [f"please add at most {MAX_NEW} tools in one pull request, one line each"]
    listed = LISTED.findall(now)
    names, urls = {n.lower() for n, _ in listed}, {same_url(u) for _, u in listed}
    errors = []
    for section, line in added:
        entry = ENTRY.fullmatch(line)
        if hidden(line):
            errors.append(f"`{clean(line)}` contains hidden or control characters")
        elif not entry:
            errors.append(f"`{clean(line)}` must be one line like: - [Name](https://example.com) - One factual sentence.")
        else:
            name, url, text = entry.groups()
            shown = clean(name, 60)
            if section not in CATEGORIES:
                errors.append(f"`{shown}` must go under one of the tool categories")
            if MARKUP.search(name) or MARKUP.search(text):
                errors.append(f"`{shown}` name and description must be plain text: no Markdown, HTML, links or @names")
            if PRAISE.search(text):
                errors.append(f"`{shown}` description must be factual; please drop \"{PRAISE.search(text)[0]}\"")
            if url_problem(url):
                errors.append(f"`{shown}` link {url_problem(url)}")
            if name.lower() in names or same_url(url) in urls:
                errors.append(f"`{shown}` is already in the list")
            names.add(name.lower())
            urls.add(same_url(url))
    return errors


class GitHub:
    def __init__(self, repo):
        self.repo = repo

    def get(self, path):
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "codeai-list-check"}
        if os.environ.get("GITHUB_TOKEN"):
            headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
        req = urllib.request.Request(f"https://api.github.com/repos/{self.repo}{path}", headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read(20_000_000))

    def readme(self, sha):
        """README.md at a commit, as text. A link, a program or a folder in its place is refused."""
        for item in self.get(f"/git/trees/{sha}")["tree"]:
            if item["path"] == README and item["mode"] == "100644" and item["type"] == "blob" and item["size"] <= MAX_BYTES:
                try:
                    return base64.b64decode(self.get(f"/git/blobs/{item['sha']}")["content"]).decode("utf-8")
                except UnicodeDecodeError:
                    raise Refused("README.md is not plain text") from None
        raise Refused("README.md must stay an ordinary text file")


def review(api, pr):
    base, head = pr["base"], pr["head"]
    if base["ref"] != base["repo"]["default_branch"]:
        raise Refused("pull requests must target the main branch")
    if (head.get("repo") or {}).get("full_name") == base["repo"]["full_name"]:
        return []  # Only maintainers can push a branch to this repository.
    files = api.get(f"/pulls/{pr['number']}/files?per_page=100")
    if [(f["filename"], f["status"]) for f in files] != [(README, "modified")]:
        other = [f"`{clean(f['filename'], 80)}`" for f in files if f["filename"] != README][:10]
        return ["a submission changes only README.md" + (", not " + ", ".join(other) if other else "")]
    start = api.get(f"/compare/{base['sha']}...{head['sha']}")["merge_base_commit"]["sha"]
    return judge(api.readme(start), api.readme(head["sha"]), api.readme(base["sha"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--pr", required=True, type=int)
    parser.add_argument("--sha", help="stop if the pull request has moved on from this commit")
    args = parser.parse_args()
    api = GitHub(args.repo)
    try:
        pr = api.get(f"/pulls/{args.pr}")
        if args.sha and pr["head"]["sha"] != args.sha:
            raise Refused("the pull request has a newer commit; that one has its own check")
        errors = review(api, pr)
    except Refused as exc:
        errors = [str(exc)]
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, TypeError) as exc:
        errors = [f"the check could not finish ({type(exc).__name__}); a maintainer will run it again"]
    for error in errors:
        print(f"::error::{error}")
    print(f"{len(errors)} to fix" if errors else "Passed. A person reads every submission before it is merged.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
