"""Render the languages panel of the profile README in its light and dark palettes.

Sums the bytes GitHub's linguist reports for every public, non-fork repository the
account owns, drops markup and notebooks, and writes metrics/languages-{light,dark}.svg.
Standard library only, so the workflow needs no install step. Reads GITHUB_TOKEN if set.

    python scripts/languages.py idriss-lemnouni
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

SKIP_REPOS = {"idriss-lemnouni", "idrisslemnouni-crypto"}
IGNORED = {"HTML", "CSS", "SCSS", "Jupyter Notebook", "TeX", "Makefile", "Batchfile", "PowerShell"}
LIMIT = 7

# Same tokens as the hero and stack plates (see docs/design.md).
THEMES = {
    "light": dict(ink="#17231F", muted="#4C5C55", faint="#7B8A83", rule="#C3CDC7", track="#E4E9E5",
                  series=["#4F6327", "#2D5B86", "#A6402B", "#C08A3E", "#6F9BB3", "#8A9A5B", "#9A3B2A"], other="#A9B5AF"),
    "dark": dict(ink="#E3EAE6", muted="#A3B2AB", faint="#73847C", rule="#2C3A35", track="#16211E",
                 series=["#B3C47A", "#86AFD6", "#E0866F", "#DDB070", "#9CC0D2", "#C9D49A", "#C98A74"], other="#5E6E67"),
}
SANS = "'IBM Plex Sans','Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'IBM Plex Mono',ui-monospace,SFMono-Regular,Consolas,monospace"


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-languages"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect(user):
    repos, page = [], 1
    while True:
        batch = get(f"https://api.github.com/users/{user}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    totals, counted = {}, 0
    for repo in repos:
        if repo["fork"] or repo["private"] or repo["name"] in SKIP_REPOS:
            continue
        langs = {k: v for k, v in get(repo["languages_url"]).items() if k not in IGNORED}
        if langs:
            counted += 1
        for name, size in langs.items():
            totals[name] = totals.get(name, 0) + size
    return totals, counted


def render(totals, counted, theme, today):
    t = THEMES[theme]
    total = sum(totals.values())
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    rows = ranked[:LIMIT]
    rest = sum(v for _, v in ranked[LIMIT:])
    if rest:
        rows.append(("Other", rest))
    W, X0, X1 = 480, 16, 464
    top, row_h = 82, 24
    H = top + row_h * len(rows) + 46
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
           f'aria-label="Languages by bytes of code across {counted} public repositories">',
           f'<text x="{X0}" y="26" font-family="{MONO}" font-size="11" letter-spacing="1.2" fill="{t["faint"]}">LANGUAGES · BYTES OF CODE</text>',
           f'<text x="{X0}" y="48" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["ink"]}">'
           f'{counted} public repositories, {len(totals)} languages</text>']
    # One stacked bar for the whole mix, then a row per language.
    x, bar_y = float(X0), 60
    for i, (name, size) in enumerate(rows):
        w = (X1 - X0) * size / total
        color = t["other"] if name == "Other" else t["series"][i]
        out.append(f'<rect x="{x:.2f}" y="{bar_y}" width="{max(w - 1.5, 0.5):.2f}" height="8" fill="{color}"/>')
        x += w
    for i, (name, size) in enumerate(rows):
        y = top + row_h * i + 16
        color = t["other"] if name == "Other" else t["series"][i]
        share = 100 * size / total
        out.append(f'<rect x="{X0}" y="{y - 9}" width="9" height="9" fill="{color}"/>')
        out.append(f'<text x="{X0 + 18}" y="{y}" font-family="{SANS}" font-size="13" fill="{t["ink"]}">{escape(name)}</text>')
        out.append(f'<rect x="180" y="{y - 6}" width="230" height="3" fill="{t["track"]}"/>')
        out.append(f'<rect x="180" y="{y - 6}" width="{230 * size / ranked[0][1]:.2f}" height="3" fill="{color}"/>')
        out.append(f'<text x="{X1}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{share:.1f}%</text>')
    fy = H - 16
    out.append(f'<line x1="{X0}" y1="{fy - 16}" x2="{X1}" y2="{fy - 16}" stroke="{t["rule"]}" stroke-width="1"/>')
    out.append(f'<text x="{X0}" y="{fy}" font-family="{MONO}" font-size="10.5" fill="{t["faint"]}">'
               f'Forks, notebooks and markup excluded · updated {today}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    user = sys.argv[1] if len(sys.argv) > 1 else "idriss-lemnouni"
    totals, counted = collect(user)
    if not totals:
        sys.exit("No language data returned; keeping the previous images.")
    today = dt.date.today().isoformat()
    out = Path(__file__).resolve().parent.parent / "metrics"
    out.mkdir(exist_ok=True)
    for theme in THEMES:
        (out / f"languages-{theme}.svg").write_text(render(totals, counted, theme, today), encoding="utf-8", newline="\n")
    print(f"{counted} repositories, {len(totals)} languages")


if __name__ == "__main__":
    main()
