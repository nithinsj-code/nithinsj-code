"""Generate a theme-aware GitHub activity stats SVG using the GitHub GraphQL API.

Standard library only. Reads GITHUB_TOKEN from the environment (never hardcoded).
Usage:
    GITHUB_TOKEN=... python scripts/stats.py --user nithinsj-code --out dist/stats.svg
    python scripts/stats.py --sample --out /tmp/stats-sample.svg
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

    # Current streak: allow today to have 0 commits if yesterday had > 0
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
    parsed = dt.date.fromisoformat(iso_date)
    return parsed.strftime("%b %d")


def _fmt_num(n: int) -> str:
    return f"{n:,}"


def render_svg(stats: dict[str, Any], login: str) -> str:
    """Render a responsive, light/dark-mode-aware SVG summary card."""
    safe_login = html.escape(login)
    period = html.escape(stats["period_range"])

    cards = [
        ("Contributions", _fmt_num(stats["total"]), period, "#22c55e"),
        ("Active Days", _fmt_num(stats["active_days"]), "Days with commits", "#3b82f6"),
        ("Longest Streak", f"{_fmt_num(stats['longest_streak'])}d", stats["longest_range"], "#a855f7"),
        ("Current Streak", f"{_fmt_num(stats['current_streak'])}d", stats["current_range"], "#f59e0b"),
    ]

    width = 860
    height = 172
    pad = 20
    gap = 14
    card_w = (width - 2 * pad - 3 * gap) / 4
    card_h = 104
    card_y = 48

    card_svg_parts: list[str] = []
    for i, (label, value, sub, accent) in enumerate(cards):
        x = pad + i * (card_w + gap)
        cx = x + card_w / 2
        card_svg_parts.append(
            f"""
    <g>
      <rect x="{x:.1f}" y="{card_y}" width="{card_w:.1f}" height="{card_h}" rx="12" class="tile"/>
      <rect x="{x + 18:.1f}" y="{card_y}" width="{card_w - 36:.1f}" height="3" rx="1.5" fill="{accent}"/>
      <text x="{cx:.1f}" y="{card_y + 30}" text-anchor="middle" class="label">{html.escape(label)}</text>
      <text x="{cx:.1f}" y="{card_y + 66}" text-anchor="middle" class="value">{html.escape(value)}</text>
      <text x="{cx:.1f}" y="{card_y + 88}" text-anchor="middle" class="sub">{html.escape(sub)}</text>
    </g>"""
        )

    cards_markup = "".join(card_svg_parts)
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="GitHub activity stats for {safe_login}">
  <style>
    :root {{
      --bg: #ffffff;
      --border: #d0d7de;
      --tile-bg: #f6f8fa;
      --tile-border: #e1e4e8;
      --title: #1f2328;
      --muted: #656d76;
      --value: #0f172a;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg: #0d1117;
        --border: #30363d;
        --tile-bg: #161b22;
        --tile-border: #30363d;
        --title: #e6edf3;
        --muted: #8b949e;
        --value: #f0f6fc;
      }}
    }}
    .bg {{ fill: var(--bg); stroke: var(--border); stroke-width: 1; }}
    .tile {{ fill: var(--tile-bg); stroke: var(--tile-border); stroke-width: 1; }}
    .title {{ font: 600 14px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: var(--title); }}
    .meta {{ font: 400 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: var(--muted); }}
    .label {{ font: 600 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: var(--muted); letter-spacing: 0.4px; text-transform: uppercase; }}
    .value {{ font: 700 28px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: var(--value); }}
    .sub {{ font: 400 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: var(--muted); }}
  </style>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="14" class="bg"/>
  <text x="{pad}" y="30" class="title">@{safe_login} · Last 12 Months</text>
  <text x="{width - pad}" y="30" text-anchor="end" class="meta">Updated {html.escape(updated)}</text>
  {cards_markup}
</svg>
"""


def sample_days() -> list[dict[str, Any]]:
    """Deterministic sample calendar for local validation only."""
    today = dt.date.today()
    days: list[dict[str, Any]] = []
    for offset in range(364, -1, -1):
        d = today - dt.timedelta(days=offset)
        if offset < 12:
            count = 3 + (offset % 4)
        elif 100 <= offset <= 124:
            count = 2 + (offset % 5)
        elif offset % 3 == 0:
            count = 1 + (offset % 6)
        else:
            count = 0
        days.append({"date": d.isoformat(), "contributionCount": count})
    return days


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate GitHub activity stats.svg")
    parser.add_argument("--user", default=os.environ.get("GITHUB_USER", "nithinsj-code"), help="GitHub username")
    parser.add_argument("--out", default="stats.svg", help="Output SVG file path")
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
    svg = render_svg(stats, args.user)

    out_dir = os.path.dirname(os.path.abspath(args.out))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(svg)

    print(
        f"Wrote {args.out}: total={stats['total']}, active_days={stats['active_days']}, "
        f"longest_streak={stats['longest_streak']}, current_streak={stats['current_streak']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
