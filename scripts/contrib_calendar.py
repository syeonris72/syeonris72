"""Draw a pastel (sky, pink, lavender) GitHub contribution calendar as contrib-calendar.svg.

Reads the calendar through the GitHub GraphQL API with your own token,
so it keeps working even when the profile's activity is set to private.

  GH_TOKEN  personal access token (read:user)
  LOGIN     GitHub username
  SAMPLE=1  draw random sample data instead (no token needed, for previewing)
"""

import datetime as dt
import json
import os
import random
import urllib.request

OUT = os.environ.get("OUT", "contrib-calendar.svg")

# Palette from the profile picture: sky -> pink -> lavender pastel
LEVEL_COLORS = {
    "NONE": "#F4F6FB",
    "FIRST_QUARTILE": "#D3E6F8",   # sky
    "SECOND_QUARTILE": "#F5CDE4",  # pink
    "THIRD_QUARTILE": "#D3C0F3",   # lavender
    "FOURTH_QUARTILE": "#AE97E6",  # deep lavender
}
TEXT = "#7A86B8"
SUBTEXT = "#9AA3C7"

CELL, GAP = 11, 3
STEP = CELL + GAP
LEFT, TOP = 34, 40

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}"""


def fetch(login: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def sample() -> dict:
    levels = list(LEVEL_COLORS)
    end = dt.date.today()
    start = end - dt.timedelta(days=364 + (end.weekday() + 1) % 7)
    weeks, week, total = [], [], 0
    d = start
    while d <= end:
        lv = random.choices(levels, weights=[60, 15, 12, 8, 5])[0]
        n = levels.index(lv) * random.randint(1, 3)
        total += n
        week.append({"date": d.isoformat(), "contributionCount": n, "contributionLevel": lv})
        if len(week) == 7:
            weeks.append({"contributionDays": week})
            week = []
        d += dt.timedelta(days=1)
    if week:
        weeks.append({"contributionDays": week})
    return {"totalContributions": total, "weeks": weeks}


def render(cal: dict) -> str:
    weeks = cal["weeks"]
    width = LEFT + len(weeks) * STEP + 6
    height = TOP + 7 * STEP + 34
    font = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" rx="14" fill="#FFFFFF"/>',
        f'<text x="{LEFT}" y="20" {font} font-size="13" font-weight="600" fill="{TEXT}">'
        f'{cal["totalContributions"]} contributions in the last year</text>',
    ]

    # month labels
    last_month = None
    for i, w in enumerate(weeks):
        first = dt.date.fromisoformat(w["contributionDays"][0]["date"])
        if first.month != last_month and first.day <= 7 and i < len(weeks) - 2:
            out.append(
                f'<text x="{LEFT + i * STEP}" y="{TOP - 6}" {font} font-size="10" '
                f'fill="{SUBTEXT}">{first.strftime("%b")}</text>'
            )
            last_month = first.month

    # weekday labels (rows: Sun=0 ... Sat=6)
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(
            f'<text x="4" y="{TOP + row * STEP + 9}" {font} font-size="10" '
            f'fill="{SUBTEXT}">{name}</text>'
        )

    # cells
    for i, w in enumerate(weeks):
        for day in w["contributionDays"]:
            row = (dt.date.fromisoformat(day["date"]).weekday() + 1) % 7
            color = LEVEL_COLORS.get(day["contributionLevel"], LEVEL_COLORS["NONE"])
            n = day["contributionCount"]
            out.append(
                f'<rect x="{LEFT + i * STEP}" y="{TOP + row * STEP}" width="{CELL}" '
                f'height="{CELL}" rx="2.5" fill="{color}"><title>{day["date"]}: '
                f'{n} contribution{"" if n == 1 else "s"}</title></rect>'
            )

    # legend
    ly = TOP + 7 * STEP + 12
    lx = width - 6 - 5 * STEP - 34
    out.append(f'<text x="{lx - 30}" y="{ly + 9}" {font} font-size="10" fill="{SUBTEXT}">Less</text>')
    for k, color in enumerate(LEVEL_COLORS.values()):
        out.append(f'<rect x="{lx + k * STEP}" y="{ly}" width="{CELL}" height="{CELL}" rx="2.5" fill="{color}"/>')
    out.append(f'<text x="{lx + 5 * STEP + 4}" y="{ly + 9}" {font} font-size="10" fill="{SUBTEXT}">More</text>')

    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    if os.environ.get("SAMPLE"):
        cal = sample()
    else:
        cal = fetch(os.environ["LOGIN"], os.environ["GH_TOKEN"])
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(cal))
    print(f"wrote {OUT}: {cal['totalContributions']} contributions")


if __name__ == "__main__":
    main()
