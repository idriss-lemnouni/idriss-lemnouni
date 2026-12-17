"""Write light and dark copies of the lowlighter contribution calendar in the profile palette.

lowlighter draws metrics/isocalendar.svg with GitHub's fixed greens and a near-white
empty day, which glares on GitHub's dark theme. This maps those colours to the olive
ramp of docs/design.md and writes metrics/isocalendar-{light,dark}.svg.

    python scripts/recolor_calendar.py
"""
from pathlib import Path

METRICS = Path(__file__).resolve().parent.parent / "metrics"

# GitHub source colour -> (light, dark). Empty day first, then contribution levels 1-4,
# then heading and body text.
MAP = {
    "#ebedf0": ("#DCE3DD", "#1C2824"),
    "#9be9a8": ("#C8D3A6", "#34442A"),
    "#40c463": ("#98AC62", "#55703A"),
    "#30a14e": ("#6C8239", "#86A050"),
    "#216e39": ("#4F6327", "#B3C47A"),
    "#0366d6": ("#4F6327", "#B3C47A"),
    "#777": ("#4C5C55", "#A3B2AB"),
    "#959da5": ("#7B8A83", "#73847C"),
}


def main():
    src = (METRICS / "isocalendar.svg").read_text(encoding="utf-8")
    for i, theme in enumerate(("light", "dark")):
        out = src
        for github, ours in MAP.items():
            out = out.replace(github, ours[i]).replace(github.upper(), ours[i])
        (METRICS / f"isocalendar-{theme}.svg").write_text(out, encoding="utf-8", newline="\n")
    print("isocalendar-light.svg, isocalendar-dark.svg")


if __name__ == "__main__":
    main()
