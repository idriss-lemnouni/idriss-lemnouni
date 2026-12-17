"""Refresh the two live figures in the profile header card.

Reads the public repository count and the contributions of the last twelve months
from the GraphQL API and rewrites the tspans with ids stat-repos and stat-contrib in
assets/header/header.svg. The embedded font already holds every digit, so only the
text changes. Standard library only. Needs GITHUB_TOKEN.

    python scripts/live_stats.py idriss-lemnouni
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

HEADER = Path(__file__).resolve().parent.parent / "assets" / "header" / "header.svg"
QUERY = """query($login: String!) { user(login: $login) {
  repositories(privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) { totalCount }
  contributionsCollection { contributionCalendar { totalContributions } } } }"""


def main():
    login = sys.argv[1] if len(sys.argv) > 1 else "idriss-lemnouni"
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-live-stats"})
    with urllib.request.urlopen(req, timeout=30) as r:
        user = json.load(r)["data"]["user"]
    values = {
        "stat-repos": f'{user["repositories"]["totalCount"]:,}',
        "stat-contrib": f'{user["contributionsCollection"]["contributionCalendar"]["totalContributions"]:,}',
    }
    svg = HEADER.read_text(encoding="utf-8")
    for sid, value in values.items():
        svg, n = re.subn(rf'(<tspan id="{sid}">)[^<]*(</tspan>)', rf"\g<1>{value}\g<2>", svg)
        if n != 1:
            sys.exit(f"{sid} not found in {HEADER}")
    HEADER.write_text(svg, encoding="utf-8", newline="\n")
    print(values)


if __name__ == "__main__":
    main()
