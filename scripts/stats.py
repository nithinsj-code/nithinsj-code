"""Generate compact light and dark GitHub activity stats SVGs via GraphQL API.

Standard library only. Reads GITHUB_TOKEN from the environment (never hardcoded).
Usage:
    GITHUB_TOKEN=... python scripts/stats.py --user nithinsj-code --out-dir dist
    python scripts/stats.py --sample --out-dir /tmp/stats-preview
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any

GRAPHQL_URL = "https://api.github.com/graphql"

DARK = {
    "name": "dark",
    "bg": "#0d1117",
    "surface": "#161b22",
    "border": "#30363d",
    "text": "#e6edf3",
    "muted": "#8b949e",
    "accent": "#14b8a6",
}

LIGHT = {
    "name": "light",
    "bg": "#ffffff",
    "surface": "#f6f8fa",
    "border": "#d0d7de",
    "text": "#1f2328",
    "muted": "#59636e",
    "accent": "#0d9488",
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace'

QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def fetch_contribution_days(login: str, token: str) -> tuple[int, list[dict[str, Any]]]:
    """Fetch the last 365 days of contribution calendar data from GitHub GraphQL."""
    now = dt.datetime.now(dt.timezone.utc)
    start = now - dt.timedelta(days=364)

    payload = json.dumps(
        {
            "query": QUERY,
            "variables": {
                "login": login,
                "from": start.strftime("%Y-%m-%dT00:00:00Z"),
                "to": now.strftime("%Y-%m-%dT23:59:59Z"),
            },
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "nithinsj-code-profile-stats",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL HTTP {exc.code}: {detail}") from exc

    if body.get("errors"):
        raise RuntimeError(f"GitHub GraphQL errors: {body['errors']}")

    user = (body.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user '{login}' not found.")

    calendar = user["contributionsCollection"]["contributionCalendar"]
    days: list[dict[str, Any]] = []
    for week in calendar.get("weeks", []):
        days.extend(week.get("contributionDays", []))

    days.sort(key=lambda d: d["date"])
    total = int(calendar.get("totalContributions", 0))
    return total, days


def compute_stats(
    days: list[dict[str, Any]],
    total_override: int | None = None,
) -> dict[str, Any]:
    """Compute total contributions, active days, longest streak, and current streak."""
    sorted_days = sorted(days, key=lambda d: d["date"])
    total = total_override if total_override is not None else sum(int(d["contributionCount"]) for d in sorted_days)
    active_days = sum(1 for d in sorted_days if int(d["contributionCount"]) > 0)

    longest_streak = 0
    longest_range = ""
    run = 0
    run_start = ""

    for d in sorted_days:
        count = int(d["contributionCount"])
        date_str = d["date"]
        if count > 0:
            if run == 0:
                run_start = date_str
            run += 1
            if run > longest_streak:
                longest_streak = run
                longest_range = f"{_fmt_short(run_start)} – {_fmt_short(date_str)}"
        else:
            run = 0

    current_streak = 0
    current_end = ""
    current_start = ""
    if sorted_days:
        idx = len(sorted_days) - 1
        if int(sorted_days[idx]["contributionCount"]) == 0 and idx > 0:
            idx -= 1
        if int(sorted_days[idx]["contributionCount"]) > 0:
            current_end = sorted_days[idx]["date"]
            while idx >= 0 and int(sorted_days[idx]["contributionCount"]) > 0:
                current_start = sorted_days[idx]["date"]
                current_streak += 1
                idx -= 1

    current_range = (
        f"{_fmt_short(current_start)} – {_fmt_short(current_end)}"
        if current_streak > 0
        else "No active streak"
    )
    period_range = (
        f"{_fmt_short(sorted_days[0]['date'])} – {_fmt_short(sorted_days[-1]['date'])}"
        if sorted_days
        else "Last 12 months"
    )

    return {
        "total": total,
        "active_days": active_days,
        "longest_streak": longest_streak,
        "longest_range": longest_range or "—",
        "current_streak": current_streak,
        "current_range": current_range,
        "period_range": period_range,
    }


def _fmt_short(iso_date: str) -> str:
    return dt.date.fromisoformat(iso_date).strftime("%b %d")


def _fmt_num(n: int) -> str:
    return f"{n:,}"


def render_svg(stats: dict[str, Any], login: str, pal: dict[str, str]) -> str:
    """Render a compact themed SVG card matching the teal + GitHub Primer palette."""
    safe_login = html.escape(login)
    period = html.escape(stats["period_range"])

    items = [
        ("CONTRIBUTIONS", _fmt_num(stats["total"]), period),
        ("ACTIVE DAYS", _fmt_num(stats["active_days"]), "last 12 months"),
        ("LONGEST STREAK", f"{_fmt_num(stats['longest_streak'])}d", stats["longest_range"]),
        ("CURRENT STREAK", f"{_fmt_num(stats['current_streak'])}d", stats["current_range"]),
    ]

    w, h = 1000, 120
    pad = 24
    col_w = (w - 2 * pad) / 4

    cols: list[str] = []
    for i, (label, value, sub) in enumerate(items):
        x = pad + i * col_w
        cx = x + col_w / 2
        if i > 0:
            cols.append(f'<line x1="{x:.1f}" y1="26" x2="{x:.1f}" y2="{h - 26}" stroke="{pal["border"]}" stroke-width="1"/>')
        cols.append(
            f'<text x="{cx:.1f}" y="40" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" '
            f'letter-spacing="1.1" fill="{pal["accent"]}" font-weight="700">{html.escape(label)}</text>'
        )
        cols.append(
            f'<text x="{cx:.1f}" y="76" text-anchor="middle" font-family="{FONT_SANS}" font-size="30" '
            f'font-weight="700" fill="{pal["text"]}">{html.escape(value)}</text>'
        )
        cols.append(
            f'<text x="{cx:.1f}" y="97" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" '
            f'fill="{pal["muted"]}">{html.escape(sub)}</text>'
        )

    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="GitHub activity stats for {safe_login}">',
            f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="{pal["surface"]}" stroke="{pal["border"]}" stroke-width="1"/>',
            f'  <rect x="24" y="0" width="90" height="3" rx="1.5" fill="{pal["accent"]}"/>',
            *cols,
            "</svg>",
            "",
        ]
    )


def sample_days() -> list[dict[str, Any]]:
    """Deterministic sample calendar for local validation only."""
    today = dt.date.today()
    days: list[dict[str, Any]] = []
    for offset in range(364, -1, -1):
        d = today - dt.timedelta(days=offset)
        if offset < 8:
            count = 2 + (offset % 3)
        elif 100 <= offset <= 118:
            count = 1 + (offset % 4)
        elif offset % 5 == 0:
            count = 1 + (offset % 5)
        else:
            count = 0
        days.append({"date": d.isoformat(), "contributionCount": count})
    return days


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate light and dark GitHub activity stats SVGs")
    parser.add_argument("--user", default=os.environ.get("GITHUB_USER", "nithinsj-code"), help="GitHub username")
    parser.add_argument("--out-dir", default=".", help="Directory to write stats.svg and stats-dark.svg")
    parser.add_argument("--sample", action="store_true", help="Use sample data instead of calling GitHub API")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if args.sample:
        days = sample_days()
        total = None
    else:
        token = os.environ.get("GITHUB_TOKEN", "").strip()
        if not token:
            print("Error: GITHUB_TOKEN environment variable is required.", file=sys.stderr)
            return 1
        total, days = fetch_contribution_days(args.user, token)

    stats = compute_stats(days, total_override=total)
    os.makedirs(args.out_dir, exist_ok=True)

    for pal, filename in ((LIGHT, "stats.svg"), (DARK, "stats-dark.svg")):
        out_path = os.path.join(args.out_dir, filename)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(render_svg(stats, args.user, pal))
        print(f"Wrote {out_path}")

    print(
        f"Stats: total={stats['total']}, active_days={stats['active_days']}, "
        f"longest_streak={stats['longest_streak']}, current_streak={stats['current_streak']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
