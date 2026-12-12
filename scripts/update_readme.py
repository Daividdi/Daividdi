#!/usr/bin/env python3
"""Refresh the 'Latest releases' block of README.md from the GitHub API."""
import json
import os
import re
import urllib.error
import urllib.request

OWNER = "Daividdi"
REPOS = [
    "moodle-mod_pdfsecure",
    "moodle-local_videoguard",
    "moodle-search_solrfile",
    "moodle-mod_rahoot",
    "rahoot_ldap",
]
START, END = "<!-- RELEASES:START -->", "<!-- RELEASES:END -->"


def api(path):
    req = urllib.request.Request(
        f"https://api.github.com/{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError:
        return None


def line(repo):
    url = f"https://github.com/{OWNER}/{repo}"
    rel = api(f"repos/{OWNER}/{repo}/releases/latest")
    if rel:
        return f"- [{repo}]({url}/releases/tag/{rel['tag_name']}) · **{rel['tag_name']}** · {rel['published_at'][:10]}"
    info = api(f"repos/{OWNER}/{repo}")
    if info:
        return f"- [{repo}]({url}) · last update {info['pushed_at'][:10]}"
    return None


def main():
    lines = [l for l in (line(r) for r in REPOS) if l]
    block = f"{START}\n" + "\n".join(lines) + f"\n{END}"
    with open("README.md", encoding="utf-8") as f:
        text = f.read()
    new = re.sub(f"{re.escape(START)}.*?{re.escape(END)}", block, text, flags=re.S)
    if new != text:
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(new)


if __name__ == "__main__":
    main()
