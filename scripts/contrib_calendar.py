"""Draw a pastel (sky, pink, lavender) GitHub contribution card as contrib-calendar.svg.

The card has the contribution calendar on top and, below it,
the organizations and an activity overview, all in one picture.

Reads everything through the GitHub GraphQL API with your own token,
so it keeps working even when the profile's activity is set to private.
Names of private repositories are never written into the picture.

  GH_TOKEN  personal access token (read:user)
  LOGIN     GitHub username
  SAMPLE=1  draw random sample data instead (no token needed, for previewing)
"""

import base64
import datetime as dt
import html
import json
import os
import random
import urllib.error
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
LINE = "#EEE8FA"
LINK = "#8C7BD6"

# Activity bars: (label, key, colour)
ACTIVITY = [
    ("Commits", "commits", "#C3AEEF"),
    ("Pull requests", "prs", "#F2B5D4"),
    ("Issues", "issues", "#9CC3EC"),
    ("Code review", "reviews", "#B9D7F2"),
]

CELL, GAP = 11, 3
STEP = CELL + GAP
LEFT, TOP = 34, 66
PAD = 20
FONT = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      totalRepositoriesWithContributedCommits
      commitContributionsByRepository(maxRepositories: 25) {
        repository {
          nameWithOwner
          isPrivate
          owner { __typename login avatarUrl(size: 48) }
        }
        contributions { totalCount }
      }
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}"""

# Listing organizations needs the read:org scope, so it is asked separately
# and simply skipped when the token does not have it.
ORG_QUERY = """
query($login: String!) {
  user(login: $login) { organizations(first: 10) { nodes { login avatarUrl(size: 48) } } }
}"""


# ---------------------------------------------------------------- data

def graphql(query: str, login: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            raise SystemExit("토큰이 거절됐어요 (401). 토큰 값이 정확한지, 만료되지 않았는지 확인해 주세요.")
        raise SystemExit(f"GitHub API 오류 {e.code}: {e.read().decode(errors='replace')[:300]}")


def fetch(login: str, token: str) -> dict:
    body = graphql(QUERY, login, token)
    if "errors" in body or not body.get("data"):
        raise SystemExit(f"GitHub API error: {body.get('errors')}")
    cc = body["data"]["user"]["contributionsCollection"]

    repos = sorted(
        cc["commitContributionsByRepository"],
        key=lambda r: -r["contributions"]["totalCount"],
    )
    public = [r["repository"]["nameWithOwner"] for r in repos if not r["repository"]["isPrivate"]]
    total_repos = max(cc["totalRepositoriesWithContributedCommits"], len(repos))

    # Organizations: the ones owning repositories you committed to, plus any the
    # token is allowed to list directly.
    orgs: dict[str, str] = {}
    for r in repos:
        owner = r["repository"]["owner"]
        if owner["__typename"] == "Organization":
            orgs.setdefault(owner["login"], owner["avatarUrl"])
    try:
        extra = graphql(ORG_QUERY, login, token)
        for o in ((extra.get("data") or {}).get("user") or {}).get("organizations", {}).get("nodes", []):
            orgs.setdefault(o["login"], o["avatarUrl"])
    except SystemExit:
        pass

    return {
        "calendar": cc["contributionCalendar"],
        "orgs": [{"login": k, "avatar": avatar_data_uri(v)} for k, v in orgs.items()],
        "repos": public[:3],
        "other_repos": max(total_repos - min(len(public), 3), 0),
        "activity": {
            "commits": cc["totalCommitContributions"],
            "prs": cc["totalPullRequestContributions"],
            "issues": cc["totalIssueContributions"],
            "reviews": cc["totalPullRequestReviewContributions"],
        },
    }


def avatar_data_uri(url: str) -> str:
    """GitHub README pictures cannot load outside images, so embed the avatar."""
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            kind = r.headers.get_content_type() or "image/png"
            return f"data:{kind};base64,{base64.b64encode(r.read()).decode()}"
    except Exception:
        return ""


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
    return {
        "calendar": {"totalContributions": total, "weeks": weeks},
        "orgs": [
            {"login": o, "avatar": avatar_data_uri(f"https://github.com/{o}.png?size=48")}
            for o in ("kwu-kdt-ai", "champ-py-bigdata")
        ],
        "repos": ["kwu-kdt-ai/seoul_bike", "eunbipark0223-max/sleep_detector", "champ-py-bigdata/paljapick"],
        "other_repos": 4,
        "activity": {"commits": 290, "prs": 12, "issues": 0, "reviews": 0},
    }


# ---------------------------------------------------------------- drawing

def text_width(s: str, size: float) -> float:
    """Rough width of a string, good enough for wrapping."""
    return sum(size * (0.36 if c in "il.,:;'|!" else 0.62 if c.isupper() else 0.55) for c in s)


def wrap(words: list[str], size: float, max_w: float) -> list[str]:
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if cur and text_width(trial, size) > max_w:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def draw_calendar(out: list, cal: dict, width: int) -> int:
    weeks = cal["weeks"]
    out.append(
        f'<text x="{LEFT}" y="30" {FONT} font-size="14" font-weight="600" fill="{TEXT}">'
        f'{cal["totalContributions"]} contributions in the last year</text>'
    )

    last_month = None
    for i, w in enumerate(weeks):
        first = dt.date.fromisoformat(w["contributionDays"][0]["date"])
        if first.month != last_month and first.day <= 7 and i < len(weeks) - 2:
            out.append(
                f'<text x="{LEFT + i * STEP}" y="{TOP - 6}" {FONT} font-size="10" '
                f'fill="{SUBTEXT}">{first.strftime("%b")}</text>'
            )
            last_month = first.month

    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(
            f'<text x="6" y="{TOP + row * STEP + 9}" {FONT} font-size="10" fill="{SUBTEXT}">{name}</text>'
        )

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

    ly = TOP + 7 * STEP + 12
    lx = width - PAD - 5 * STEP - 30
    out.append(f'<text x="{lx - 30}" y="{ly + 9}" {FONT} font-size="10" fill="{SUBTEXT}">Less</text>')
    for k, color in enumerate(LEVEL_COLORS.values()):
        out.append(f'<rect x="{lx + k * STEP}" y="{ly}" width="{CELL}" height="{CELL}" rx="2.5" fill="{color}"/>')
    out.append(f'<text x="{lx + 5 * STEP + 4}" y="{ly + 9}" {FONT} font-size="10" fill="{SUBTEXT}">More</text>')
    return ly + CELL


def draw_orgs(out: list, orgs: list, x: int, y: int, max_x: int) -> int:
    out.append(f'<text x="{x}" y="{y}" {FONT} font-size="13" font-weight="600" fill="{TEXT}">Organizations</text>')
    cx, cy = x, y + 14
    h = 30
    for k, o in enumerate(orgs):
        name = "@" + o["login"]
        w = int(10 + 20 + 8 + text_width(name, 12) + 14)
        if cx + w > max_x and cx > x:
            cx, cy = x, cy + h + 8
        fill = ["#EEF5FD", "#FCEFF6", "#F4EFFD"][k % 3]
        out.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="{h}" rx="15" fill="{fill}"/>')
        ax, ay = cx + 6, cy + 5
        if o["avatar"]:
            out.append(
                f'<clipPath id="av{k}"><rect x="{ax}" y="{ay}" width="20" height="20" rx="6"/></clipPath>'
                f'<image href="{o["avatar"]}" x="{ax}" y="{ay}" width="20" height="20" clip-path="url(#av{k})"/>'
            )
        else:
            out.append(f'<rect x="{ax}" y="{ay}" width="20" height="20" rx="6" fill="#FFFFFF"/>')
            out.append(
                f'<text x="{ax + 10}" y="{ay + 14}" text-anchor="middle" {FONT} font-size="11" '
                f'font-weight="600" fill="{LINK}">{html.escape(o["login"][0].upper())}</text>'
            )
        out.append(
            f'<text x="{ax + 28}" y="{cy + 19}" {FONT} font-size="12" font-weight="600" '
            f'fill="{TEXT}">{html.escape(name)}</text>'
        )
        cx += w + 8
    return cy + h


def draw_activity(out: list, data: dict, x: int, y: int, max_x: int) -> int:
    out.append(f'<text x="{x}" y="{y}" {FONT} font-size="13" font-weight="600" fill="{TEXT}">Activity overview</text>')

    # "Contributed to a, b, c and N other repositories" with repo names highlighted
    repos = data["repos"]
    tokens = [("Contributed to", False)]
    for i, r in enumerate(repos):
        sep = "," if i < len(repos) - 1 or data["other_repos"] else ""
        tokens.append((r + sep, True))
    if data["other_repos"]:
        n = data["other_repos"]
        tokens += [("and", False), (f"{n} other {'repository' if n == 1 else 'repositories'}", False)]

    size, line_h = 12, 18
    ty = y + 22
    lines, cur, cur_w = [], [], 0.0
    space = text_width(" ", size)
    for t, hl in tokens:
        w = text_width(t, size) + (space if cur else 0)
        if cur and x + cur_w + w > max_x:
            lines.append(cur)
            cur, cur_w = [], 0.0
            w = text_width(t, size)
        cur.append((t, hl))
        cur_w += w
    if cur:
        lines.append(cur)
    for li, parts in enumerate(lines):
        spans = []
        for pi, (t, hl) in enumerate(parts):
            lead = " " if pi else ""
            color = LINK if hl else SUBTEXT
            weight = ' font-weight="600"' if hl else ""
            spans.append(f'<tspan fill="{color}"{weight}>{html.escape(lead + t)}</tspan>')
        out.append(
            f'<text x="{x}" y="{ty + li * line_h}" {FONT} font-size="{size}" xml:space="preserve">{"".join(spans)}</text>'
        )
    by = ty + len(lines) * line_h + 6

    # bars
    act = data["activity"]
    total = sum(act.values()) or 1
    label_w, pct_w = 92, 40
    track_x = x + label_w
    track_w = max_x - track_x - pct_w
    for k, (label, key, color) in enumerate(ACTIVITY):
        row_y = by + k * 20
        pct = round(act[key] * 100 / total)
        out.append(f'<text x="{x}" y="{row_y + 9}" {FONT} font-size="11" fill="{SUBTEXT}">{label}</text>')
        out.append(f'<rect x="{track_x}" y="{row_y}" width="{track_w}" height="10" rx="5" fill="#F4F6FB"/>')
        if act[key]:
            fw = max(track_w * act[key] / total, 10)
            out.append(f'<rect x="{track_x}" y="{row_y}" width="{fw:.1f}" height="10" rx="5" fill="{color}"/>')
        out.append(
            f'<text x="{max_x}" y="{row_y + 9}" text-anchor="end" {FONT} font-size="11" '
            f'font-weight="600" fill="{TEXT}">{pct}%</text>'
        )
    return by + len(ACTIVITY) * 20 - 10


def render(data: dict) -> str:
    cal = data["calendar"]
    width = LEFT + len(cal["weeks"]) * STEP + PAD
    body = []

    cal_bottom = draw_calendar(body, cal, width)

    div_y = cal_bottom + 18
    body.append(f'<line x1="{PAD}" y1="{div_y}" x2="{width - PAD}" y2="{div_y}" stroke="{LINE}"/>')

    sec_y = div_y + 30
    mid = width * 0.42
    org_bottom = draw_orgs(body, data["orgs"], PAD, sec_y, int(mid - 20))
    body.append(f'<line x1="{mid:.0f}" y1="{sec_y - 14}" x2="{mid:.0f}" y2="{sec_y + 110}" stroke="{LINE}"/>')
    act_bottom = draw_activity(body, data, int(mid + 24), sec_y, width - PAD)

    height = int(max(org_bottom, act_bottom, sec_y + 110) + PAD)
    head = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<defs><linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#DBEBF8"/><stop offset="0.5" stop-color="#FAEDF7"/>'
        '<stop offset="1" stop-color="#E6DCFA"/></linearGradient></defs>',
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" fill="#FFFFFF" '
        f'stroke="url(#edge)" stroke-width="2"/>',
    ]
    return "\n".join(head + body + ["</svg>"])


def main() -> None:
    if os.environ.get("SAMPLE"):
        data = sample()
    else:
        token = os.environ.get("GH_TOKEN", "").strip()
        if not token:
            raise SystemExit(
                "토큰이 비어 있어요. 저장소 Settings → Secrets and variables → Actions에 "
                "PROFILE_CONTRIBUTION (또는 PROFILE_CALENDAR_TOKEN) secret이 있는지 확인해 주세요."
            )
        data = fetch(os.environ["LOGIN"], token)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(data))
    print(f"wrote {OUT}: {data['calendar']['totalContributions']} contributions")


if __name__ == "__main__":
    main()
