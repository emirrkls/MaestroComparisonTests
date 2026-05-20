#!/usr/bin/env python3
"""Update open GitHub issues from issues/*.md (symptom-only bodies)."""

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


def parse_issue_file(path: Path) -> tuple[int, str, str]:
    match = re.match(r"(\d+)-", path.name)
    if not match:
        raise ValueError(f"Expected numeric prefix in {path.name}")
    number = int(match.group(1))
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError(f"Expected H1 title in {path}")
    title = lines[0][2:].strip()
    body = "\n".join(lines[1:]).strip()
    return number, title, body


def api_request(method: str, url: str, token: str, payload: dict | None = None) -> dict:
    data = None
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "MaestroComparisonTests-issue-sync",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API {exc.code} for {url}: {detail}") from exc


def main() -> int:
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        print("GITHUB_TOKEN is not set.", file=sys.stderr)
        return 1

    root = Path(__file__).resolve().parents[1]
    issue_dir = root / "issues"
    updated: list[str] = []

    for path in sorted(issue_dir.glob("*.md")):
        number, title, body = parse_issue_file(path)
        url = f"{API}/{number}"
        api_request("PATCH", url, token, {"title": title, "body": body})
        updated.append(f"#{number}: {title}")

    print(f"Updated {len(updated)} issue(s).")
    for line in updated:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
