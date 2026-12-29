"""Draw assets/github-activity.svg from the GitHub API. Standard library only.

Run by .github/workflows/update-activity.yml. If the API call fails, the script
exits before writing, so the last good image stays in the repository.
"""
import json
import os
import sys
import urllib.request
from collections import Counter
from pathlib import Path

LOGIN = "HosseinShahverdi"
OUT = Path(__file__).resolve().parent.parent / "assets" / "github-activity.svg"
BG, BG2, ACCENT, ACCENT2 = "#080D0A", "#111B15", "#39FF88", "#00C96B"
TEXT, MUTED, BORDER = "#E5EEE7", "#91A497", "#204B34"
SHADES = [ACCENT, ACCENT2, "#0A8F52", "#2C6B4A", MUTED]
MONO = ("ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',"
        "'Liberation Mono',monospace")
QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection { contributionCalendar {
      totalContributions
      weeks { contributionDays { contributionCount } }
    } }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
        edges { size node { name } }
      } }
    }
  }
}"""


def fetch(token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": LOGIN},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        sys.exit(f"GitHub API error: {payload.get('errors')}")
    return payload["data"]["user"]


def summarize(user):
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = [[d["contributionCount"] for d in w["contributionDays"]] for w in calendar["weeks"]]
    longest = run = 0
    for count in (c for week in weeks for c in week):
        run = run + 1 if count else 0
        longest = max(longest, run)
    sizes = Counter()
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            sizes[edge["node"]["name"]] += edge["size"]
    total = sum(sizes.values())
    languages = [(name, size / total) for name, size in sizes.most_common(4)] if total else []
    return calendar["totalContributions"], longest, [sum(w) for w in weeks], languages


def text(x, y, size, fill, value, anchor="start"):
    value = value.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{value}</text>'


def draw(total, longest, weekly, languages):
    parts = [
        text(28, 58, 38, ACCENT, f"{total:,}"),
        text(28, 86, 18, MUTED, "contributions, last 12 months"),
        text(812, 58, 38, TEXT, f"{longest} day{'' if longest == 1 else 's'}", "end"),
        text(812, 86, 18, MUTED, "longest streak", "end"),
    ]
    peak, step = max(weekly + [1]), 784 / max(len(weekly), 1)
    for i, count in enumerate(weekly):
        height = 3 + 61 * count / peak
        parts.append(f'<rect x="{28 + i * step:.1f}" y="{172 - height:.1f}" width="{step - 4:.1f}" '
                     f'height="{height:.1f}" rx="1.5" fill="{ACCENT2 if count else BORDER}"/>')
    x = 28.0
    shares = languages + ([("Other", 1 - sum(s for _, s in languages))] if languages else [])
    shares = [(n, s) for n, s in shares if s > 0.001]
    for (_, share), shade in zip(shares, SHADES):
        width = 784 * share
        parts.append(f'<rect x="{x:.1f}" y="200" width="{max(width - 3, 1):.1f}" height="10" fill="{shade}"/>')
        x += width
    for i, ((name, share), shade) in enumerate(zip(shares, SHADES)):
        left, top = 28 + (i % 3) * 264, 242 + (i // 3) * 30
        parts.append(f'<rect x="{left}" y="{top - 13}" width="13" height="13" rx="2" fill="{shade}"/>')
        parts.append(text(left + 22, top, 18, TEXT, f"{name} {share:.0%}"))
    summary = (f"{total:,} contributions in the last 12 months, longest streak {longest} days. "
               "Bars show weekly contributions. Languages by code size in public repositories.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="292" viewBox="0 0 840 292" '
            f'role="img" aria-labelledby="t d" font-family="{MONO}">\n'
            f'<title id="t">GitHub activity</title>\n<desc id="d">{summary}</desc>\n'
            f'<rect x=".75" y=".75" width="838.5" height="290.5" rx="10" fill="{BG}" '
            f'stroke="{BORDER}" stroke-width="1.5"/>\n' + "\n".join(parts) + "\n</svg>\n")


if __name__ == "__main__":
    token = os.environ.get("GITHUB_TOKEN") or sys.exit("GITHUB_TOKEN is not set")
    OUT.write_text(draw(*summarize(fetch(token))), encoding="utf-8")
    print(f"Wrote {OUT}")
