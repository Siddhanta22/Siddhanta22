"""Rewrites the "Recently shipped" list in README.md from the latest commits on my public repos.

Runs in the update-readme workflow. Standard library only.
"""
import json
import os
import re
import urllib.request
from pathlib import Path

USER = "Siddhanta22"
SKIP = {USER}  # this profile repo
SHOW = 5
README = Path(__file__).resolve().parent.parent / "README.md"


def get(path):
    req = urllib.request.Request(f"https://api.github.com{path}", headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def latest_change(repo):
    """The newest commit that isn't a merge, as (date, message, url)."""
    for c in get(f"/repos/{USER}/{repo}/commits?per_page=15"):
        message = c["commit"]["message"].split("\n")[0].strip()
        if len(c.get("parents", [])) > 1 or message.startswith("Merge "):
            continue
        return c["commit"]["author"]["date"][:10], message, c["html_url"]
    return None


def main():
    repos = get(f"/users/{USER}/repos?sort=pushed&per_page=20&type=owner")
    lines = []
    for r in repos:
        if r["fork"] or r["private"] or r["name"] in SKIP:
            continue
        change = latest_change(r["name"])
        if change:
            date, message, url = change
            lines.append(f"- **[{r['name']}]({r['html_url']})** · [{message}]({url}) <sub>{date}</sub>")
        if len(lines) == SHOW:
            break
    text = README.read_text()
    block = "<!-- recent:start -->\n" + "\n".join(lines) + "\n<!-- recent:end -->"
    README.write_text(re.sub(r"<!-- recent:start -->.*?<!-- recent:end -->", lambda _: block, text, flags=re.S))


if __name__ == "__main__":
    main()
