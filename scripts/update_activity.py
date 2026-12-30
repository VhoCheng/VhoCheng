"""Build the profile's monthly chart with the Python standard library."""

import argparse
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
import os
from pathlib import Path
import time
from urllib.error import URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
QUERY = """query ProfileCalendar($who:String!, $start:DateTime!, $end:DateTime!) {
  user(login:$who) {
    contributionsCollection(from:$start, to:$end) {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""


def month_start(end, back):
    year, month = divmod(12 * end.year + end.month - 1 - back, 12)
    return date(year, month + 1, 1)


def validate(days, end):
    first = month_start(end, 11)
    expected = {(first + timedelta(days=i)).isoformat()
                for i in range((end - first).days + 1)}
    if set(days) != expected:
        raise ValueError("Calendar does not cover the requested dates.")
    if any(type(n) is not int or n < 0 for n in days.values()):
        raise ValueError("Invalid contribution count.")


def parse_calendar(payload, end):
    first = month_start(end, 11)
    if not isinstance(payload, dict) or payload.get("errors"):
        raise ValueError("GitHub did not return a complete calendar.")
    days = {}
    try:
        cal = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
        total = cal["totalContributions"]
        for week in cal["weeks"]:
            for day in week["contributionDays"]:
                key = day["date"]
                current = date.fromisoformat(key)
                if first <= current <= end:
                    if key in days:
                        raise ValueError("Duplicate day in GitHub calendar.")
                    days[key] = day["contributionCount"]
    except (KeyError, TypeError) as exc:
        raise ValueError("Malformed response from GitHub.") from exc
    validate(days, end)
    if type(total) is not int or sum(days.values()) != total:
        raise ValueError("Monthly sum and GitHub total disagree.")
    return days


def fetch(end):
    token = os.getenv("GH_TOKEN")
    if not token:
        raise RuntimeError("Missing workflow token. Existing charts remain unchanged.")
    variables = {"who": os.getenv("GITHUB_REPOSITORY_OWNER", "VhoCheng"),
                 "start": f"{month_start(end, 11)}T00:00:00Z",
                 "end": f"{end}T23:59:59Z"}
    request = Request("https://api.github.com/graphql",
                      data=json.dumps({"query": QUERY, "variables": variables}).encode(),
                      headers={"Authorization": "Bearer " + token,
                               "User-Agent": "profile-monthly-chart",
                               "Content-Type": "application/json"})
    for delay in (0, 5, 20):
        time.sleep(delay)
        try:
            with urlopen(request, timeout=30) as response:
                return parse_calendar(json.load(response), end)
        except (URLError, TimeoutError, ValueError) as exc:
            failure = exc
    raise RuntimeError("Calendar update failed. Existing charts retained.") from failure


def f(v):
    return str(round(v, 3)).removesuffix(".0")


def curve(points):
    # Monotone cubic interpolation. A zero count stays on the baseline,
    # and the curve never exceeds the two adjacent monthly observations.
    dy = [b[1] - a[1] for a, b in zip(points, points[1:])]
    slopes = [dy[0]] + [0 if a * b <= 0 else 2 * a * b / (a + b)
                        for a, b in zip(dy, dy[1:])] + [dy[-1]]
    controls = []
    d = "M" + " ".join(map(f, points[0]))
    for i, ((x, y), (u, v)) in enumerate(zip(points, points[1:])):
        step = (u - x) / 3
        ctrl = (x + step, y + slopes[i] / 3, u - step, v - slopes[i+1] / 3, u, v)
        controls.append((y, ctrl[1], ctrl[3], v))
        d += "C" + " ".join(map(f, ctrl))

    def height(i, offset):
        # The cubic uses linear x. Read the true line height at either edge
        # of each number, leaving a gap even beside a steep peak.
        fraction = max(0, min(len(dy), i + offset / (points[1][0] - points[0][0])))
        k = min(int(fraction), len(dy) - 1)
        t = fraction - k
        a, b, c, d = controls[k]
        return a*(1-t)**3 + 3*b*t*(1-t)**2 + 3*c*t*t*(1-t) + d*t**3

    return d, height


# The curve and all observations remain visible throughout the loop.
MOTION = """
.wake,.glint{stroke-dasharray:54 1100;stroke-dashoffset:62;opacity:0;animation:pass 14s linear -1.2s infinite}
.glint{stroke-dasharray:12 1142;animation-delay:-1.62s}
@keyframes pass{
 0%{stroke-dashoffset:62;opacity:0}
 6%{opacity:.94}
 70%{opacity:.94}
 78%,100%{stroke-dashoffset:-1015;opacity:0}
}
.ripple{animation:ring 8.7s ease-out -1.1s infinite;opacity:0}
@keyframes ring{0%,41%,100%{opacity:0;transform:scale(1)}
 6%{opacity:.53}40%{opacity:0;transform:scale(2.45)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def render(days, compact, animated):
    end = date.fromisoformat(max(days))
    validate(days, end)
    months = [month_start(end, i) for i in reversed(range(12))]
    values = [sum(n for key, n in days.items() if key[:7] == str(m)[:7]) for m in months]
    labels = [MONTHS[m.month - 1] for m in months]
    total, active = sum(values), sum(n > 0 for n in days.values())
    first = months[0]
    start_label = f"1 {labels[0]}" + (f" {first.year}" if first.year != end.year else "")
    dates = f"{start_label} – {end.day} {labels[-1]} {end.year}"
    title = (f"{total:,} contribution{'s' if total != 1 else ''} · "
             f"{active} active day{'s' if active != 1 else ''}")
    alt = (f"GitHub contributions, {dates}. {title}. " +
           ". ".join(f"{m} {d.year}: {n}" for m, d, n in zip(labels, months, values)) + ".")
    ink, jade, paper, muted = "#173e47", "#327b77", "#f4f8f6", "#446968"
    w, h, edge, base, rise = (325, 189, 17, 157, 70) if compact else (870, 214, 41, 170, 117)
    step = (w - 2 * edge) / 11
    peak = max(values)
    # Keep the title clear if the highest month moves to the right next year.
    if not compact and max(values[5:]):
        rise = min(rise, 58 * peak / max(values[5:]))
    pts = [(edge + i * step, base - v * rise / max(1, peak)) for i, v in enumerate(values)]
    d, height = curve(pts)
    art = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*2}" height="{h*2}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(alt)}">',
           f'<title>{escape(alt)}</title>',
           '<defs><linearGradient id="water" x1="0" x2="0" y1="0" y2="1">'
           '<stop offset="0" stop-color="#378c80" stop-opacity=".44"/>'
           '<stop offset=".66" stop-color="#76bcad" stop-opacity=".29"/>'
           '<stop offset="1" stop-color="#86c7b6" stop-opacity=".12"/></linearGradient>',
           '<style>text{font-family:"Segoe UI",-apple-system,BlinkMacSystemFont,'
           'Arial,sans-serif;font-variant-numeric:tabular-nums}'
           + (MOTION if animated else "") + '</style></defs>',
           f'<rect width="{w}" height="{h}" fill="{paper}"/>']

    def text(x, y, s, size, color, anchor="middle", weight=400):
        art.append(f'<text x="{f(x)}" y="{f(y)}" font-size="{f(size)}" fill="{color}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')

    right = w - (15 if compact else 30)
    text(right, 23 if compact else 45, dates, 13.5 if compact else 15, muted, "end")
    size = (17.6 if compact else 24) * min(1, 34 / len(title))
    text(right, 48 if compact else 80, title, size, ink, "end", 600)
    art += [f'<path d="{d}V{base}H{edge}Z" fill="url(#water)"/>',
            f'<path d="M{edge} {base}H{w-edge}" stroke="{jade}" stroke-width=".75" opacity=".25"/>',
            '<g fill="none" stroke-linecap="round" stroke-linejoin="round">',
            f'<path d="{d}" stroke="{jade}" stroke-width="{1.55 if compact else 2.05}"/>']
    if animated and peak:
        for name, color, width in (("wake", "#71bcb0", 1.5), ("glint", "#fff4c8", 1.6)):
            art.append(f'<path class="{name}" d="{d}" pathLength="1000" '
                       f'stroke="{color}" stroke-width="{width - (.3 if compact else 0)}" opacity="0"/>')
    art.append('</g>')
    for i, ((x, y), v) in enumerate(zip(pts, values)):
        top = peak > 0 and v == peak
        dot = (2.5 if compact else 3.4) + (.75 if top else 0)
        color = "#cb8831" if top else jade
        art.append(f'<g transform="translate({f(x)} {f(y)})">')
        if animated and top and i == values.index(peak):
            art.append(f'<circle class="ripple" r="{dot+.6}" stroke="#d3a04f" '
                       'opacity="0" stroke-width=".85" fill="none"/>')
        art.append(f'<circle r="{dot}" fill="{color}" stroke="{paper}" '
                   f'stroke-width="{2.2 if compact else 2.7}" paint-order="stroke fill"/></g>')
        vsize = min(12.5, 38 / len(str(v))) if compact else 15.6
        half = vsize * .32 * len(str(v))
        shift = 0
        if compact and half < 10:
            slope = height(i, half) - height(i, -half)
            shift = max(-4, min(4, slope * .23))
        ceiling = min(height(i, shift - half), height(i, shift + half))
        baseline = min(y - (8.5 if compact else 10), ceiling - (4 if compact else 5))
        text(x + shift, baseline, v, vsize, ink, weight=600)
        text(x, base + (19 if compact else 25), labels[i], 11.5 if compact else 14, muted)
    art.append('</svg>')
    return "\n".join(art) + "\n"


def build(days, folder):
    # Validate all four variants before replacing any tracked file.
    charts = {}
    for compact in (False, True):
        for animated in (False, True):
            name = "activity" + ("-compact" if compact else "") + ("" if animated else "-still")
            svg = render(days, compact, animated)
            ElementTree.fromstring(svg)
            charts[folder / (name + ".svg")] = svg
    folder.mkdir(parents=True, exist_ok=True)
    for dest, content in charts.items():
        temp = dest.with_suffix(".svg.tmp")
        temp.write_text(content, encoding="utf-8")
        temp.replace(dest)
    print(f"{min(days)} through {max(days)}: {sum(days.values())} contributions, "
          f"{sum(n > 0 for n in days.values())} active days.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, help="Offline JSON mapping ISO dates to counts.")
    parser.add_argument("--output", type=Path, default=ROOT / "assets/print")
    args = parser.parse_args()
    if args.snapshot:
        data = json.loads(args.snapshot.read_text(encoding="utf-8"))
    else:
        data = fetch(datetime.now(timezone.utc).date() - timedelta(days=1))
    build(data, args.output)
