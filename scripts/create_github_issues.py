#!/usr/bin/env python3
"""Create GitHub issues from issues/*.md via REST API."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "emirrkls"
REPO = "MaestroComparisonTests"
API = f"https://api.github.com/repos/{OWNER}/{REPO}/issues"

LABELS_BY_FILE: dict[str, list[str]] = {
    "07-reserve-second-line.md": ["benchmark", "runtime-error"],
}


def parse_issue_file(path: Path) -> tuple[str, str, list[str]]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError(f"Expected H1 title in {path}")
    title = lines[0][2:].strip()
    body = "\n".join(lines[1:]).strip()
    labels = ["benchmark", "business-logic"]
    labels = LABELS_BY_FILE.get(path.name, labels)
    return title, body, labels


def api_request(method: str, url: str, token: str, payload: dict | None = None) -> dict:
    data = None
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "MaestroComparisonTests-issue-bootstrap",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API {exc.code} for {url}: {detail}") from exc


def existing_issue_titles(token: str) -> set[str]:
    titles: set[str] = set()
    page = 1
    while True:
        url = f"{API}?state=all&per_page=100&page={page}"
        batch = api_request("GET", url, token)
        if not batch:
            break
        for item in batch:
            titles.add(item["title"].strip())
        if len(batch) < 100:
            break
        page += 1
    return titles


def main() -> int:
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        print("GITHUB_TOKEN is not set.", file=sys.stderr)
        return 1

    root = Path(__file__).resolve().parents[1]
    issue_dir = root / "issues"
    files = sorted(issue_dir.glob("*.md"))
    if not files:
        print("No issue files found.", file=sys.stderr)
        return 1

    have = existing_issue_titles(token)
    created: list[str] = []
    skipped: list[str] = []

    for path in files:
        title, body, labels = parse_issue_file(path)
        if title in have:
            skipped.append(title)
            continue
        footer = (
            "\n\n---\n"
            f"_Benchmark scenario `{path.stem}` — verification: "
            f"`python -m unittest` (see repo `tests/`)._"
        )
        result = api_request(
            "POST",
            API,
            token,
            {"title": title, "body": body + footer, "labels": labels},
        )
        created.append(f"#{result['number']}: {result['title']} -> {result['html_url']}")
        have.add(title)

    print(f"Created {len(created)} issue(s).")
    for line in created:
        print(line)
    if skipped:
        print(f"Skipped {len(skipped)} duplicate title(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
