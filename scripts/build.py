#!/usr/bin/env python3
"""Builds everything that follows from tools.json: the year picture, the calendar and the marked parts of README.md.

    scripts/build.py           write the files
    scripts/build.py --check   write nothing, fail if a file is out of date or a rule is broken

Needs only Python. Nobody edits the calendar by hand: add a tool to tools.json and run this script.
"""
import datetime
import json
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = "https://github.com/capwe/365-open-source-tools"
START, DAYS = datetime.date(2027, 1, 1), 365
STATUS = {"building": "🔨 in the works", "released": "✅ released"}
FIELDS = {"day", "name", "summary", "kind", "repo", "license", "status", "images", "de"}
MAX_IMAGE = 400_000   # bytes; films live in the tool's own repository


def date(day):
    return START + datetime.timedelta(days=day - 1)


def folder(tool):
    return f"tools/{tool['day']:03}-{tool['name']}"


def idea_link(day):
    return f"{HOME}/issues/new?" + urllib.parse.urlencode({"template": "tool-idea.yml", "title": f"Idea {day:03}: "})


def problems(tools):
    """Everything in tools.json that breaks a rule."""
    seen = set()
    for t in tools:
        who = f"day {t.get('day')}"
        if set(t) != FIELDS:
            yield f"{who}: fields missing or unknown: {sorted(set(t) ^ FIELDS)}"
            continue
        if not (isinstance(t["day"], int) and 1 <= t["day"] <= DAYS) or t["day"] in seen:
            yield f"{who}: the day must be a free number from 1 to {DAYS}"
            continue
        seen.add(t["day"])
        if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", t["name"]):
            yield f"{who}: the name may contain only a-z, 0-9, dot and dash"
            continue
        if t["status"] not in STATUS:
            yield f"{who}: unknown status {t['status']}"
        if not t["repo"].startswith("https://"):
            yield f"{who}: the repository needs an https link"
        if "|" in t["summary"] or "\n" in t["summary"] or len(t["summary"]) > 160:
            yield f"{who}: the summary is one line of up to 160 characters without |"
        if not (ROOT / folder(t) / "README.md").is_file():
            yield f"{who}: {folder(t)}/README.md is missing"
        if t["status"] == "released" and not t["images"]:
            yield f"{who}: a released tool shows at least one picture"
        if set(t["de"]) != {"summary", "kind", "images"} or set(t["de"]["images"]) != set(t["images"]):
            yield f"{who}: \"de\" needs summary, kind and a text for every picture"
        for name in t["images"]:
            f = ROOT / folder(t) / name
            if not f.is_file() or f.stat().st_size > MAX_IMAGE:
                yield f"{who}: {folder(t)}/{name} is missing or larger than {MAX_IMAGE // 1000} kB"


def picture(tools, height=430):
    """The year as 365 squares, one per day, weeks from left to right. 430 high for the README, 640 as preview for links."""
    status = {t["day"]: t["status"] for t in tools}
    released = sum(s == "released" for s in status.values())
    step, top, left = 22, height - 205, 57
    cells, months = [], []
    for day in range(1, DAYS + 1):
        d = date(day)
        week = (day - 1 + START.weekday()) // 7
        x, y = left + week * step, top + d.weekday() * step
        kind = status.get(day, "open")
        cells.append(f'<rect class="{kind}" x="{x}" y="{y}" width="16" height="16" rx="4" style="animation-delay:{week * 0.07:.2f}s"/>')
        if d.day == 1:
            months.append(f'<text class="month" x="{x + (step if d.weekday() else 0)}" y="{top - 12}">{d:%b}</text>')
    y = (height - 430) // 3
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 {height}" role="img" aria-label="{released} of {DAYS} tools released">
<style>
text {{ font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif; fill: #eef2ff }}
.month {{ font-size: 15px; fill: #8b97c4 }}
.open {{ fill: #8fa2ff; opacity: .14; animation: wave 7s ease-in-out infinite }}
.building {{ fill: #ffb454; animation: pulse 2.4s ease-in-out infinite }}
.released {{ fill: #4ade9f }}
@keyframes wave {{ 0%, 24%, 100% {{ opacity: .14 }} 12% {{ opacity: .42 }} }}
@keyframes pulse {{ 50% {{ opacity: .45 }} }}
@media (prefers-reduced-motion: reduce) {{ rect {{ animation: none !important }} }}
</style>
<defs>
<linearGradient id="night" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0b1026"/><stop offset="1" stop-color="#1b1740"/></linearGradient>
<linearGradient id="light" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#7c9cff"/><stop offset="1" stop-color="#4ade9f"/></linearGradient>
</defs>
<rect width="1280" height="{height}" rx="28" fill="url(#night)"/>
<text x="52" y="{150 + y}" style="font-size:132px;font-weight:800;letter-spacing:-5px;fill:url(#light)">365</text>
<text x="318" y="{103 + y}" style="font-size:50px;font-weight:700;letter-spacing:-1px">Open Source Tools</text>
<text x="320" y="{147 + y}" style="font-size:25px;fill:#aab6e8">One new tool every day in 2027</text>
<text x="1223" y="{103 + y}" text-anchor="end" style="font-size:40px;font-weight:700">{released} / {DAYS}</text>
<text x="1223" y="{141 + y}" text-anchor="end" style="font-size:20px;fill:#8b97c4">released so far</text>
{"".join(months)}
{chr(10).join(cells)}
</svg>
'''


def month_page(month, tools):
    first = datetime.date(START.year, month, 1)
    by_day = {t["day"]: t for t in tools}
    lines = [f"# {first:%B %Y}", "", "<!-- Generated by scripts/build.py from tools.json. Do not edit by hand. -->", "",
             "| Day | Date | Tool | Status |", "|---|---|---|---|"]
    for day in range(1, DAYS + 1):
        d = date(day)
        if d.month != month:
            continue
        if t := by_day.get(day):
            lines.append(f"| **{day:03}** | {d:%b} {d.day} | **[{t['name']}](../{folder(t)}/README.md)**: {t['summary']} | {STATUS[t['status']]} |")
        else:
            lines.append(f"| {day:03} | {d:%b} {d.day} | Idea {day:03} | 💡 [open, suggest one]({idea_link(day)}) |")
    near = [(m, f"{datetime.date(START.year, m, 1):%B}") for m in (month - 1, month + 1) if 1 <= m <= 12]
    links = [f"[{'←' if m < month else ''}{' ' if m < month else ''}{name}{' →' if m > month else ''}]({m:02}-{name.lower()}.md)" for m, name in near]
    return "\n".join([*lines, "", " · ".join([*links, "[Back to the start](../README.md)"]), ""])


def latest(tools):
    """The newest tool with its pictures, for the top of the README."""
    t = max(tools, key=lambda t: t["day"])
    d = date(t["day"])
    pictures = [(f"{folder(t)}/{name}", text) for name, text in t["images"].items()][:2]
    table = ["| " + " | ".join(text for _, text in pictures) + " |", "|" + "---|" * len(pictures),
             "| " + " | ".join(f"![{text}]({path})" for path, text in pictures) + " |", ""] if pictures else []
    return "\n".join([f"### Day {t['day']:03} · {t['name']}", "", f"**{t['summary']}**", "", *table,
                      f"{t['kind']} · {t['license']} · {d:%B} {d.day} · {STATUS[t['status']]} · [Read more]({folder(t)}/README.md) · [Repository]({t['repo']})"])


def months(tools):
    cells = []
    for m in range(1, 13):
        first = datetime.date(START.year, m, 1)
        done = sum(t["status"] == "released" and date(t["day"]).month == m for t in tools)
        size = ((first + datetime.timedelta(days=32)).replace(day=1) - first).days
        name = f"{first:%B}"
        cells.append(f'<td align="center" width="253"><a href="calendar/{m:02}-{name.lower()}.md"><b>{name}</b></a><br>{done} of {size}</td>')
    rows = ["<tr>" + "".join(cells[i:i + 4]) + "</tr>" for i in range(0, 12, 4)]
    return "\n".join(["<table>", *rows, "</table>"])


def fill(text, name, content):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        sys.exit(f"README.md needs exactly one pair of {start} and {end}")
    return text[:text.index(start) + len(start)] + "\n" + content + "\n" + text[text.index(end):]


def broken_links():
    for f in [*ROOT.glob("*.md"), *ROOT.glob("*/*.md"), *ROOT.glob("tools/*/*.md")]:
        text = f.read_text()
        for link in re.findall(r"\]\(([^)#\s]+)", text) + re.findall(r'(?:src|href)="([^"#]+)"', text):
            if "://" not in link and not (f.parent / link).exists():
                yield f"{f.relative_to(ROOT)}: {link} leads nowhere"


def main():
    check = "--check" in sys.argv[1:]
    tools = json.loads((ROOT / "tools.json").read_text())
    errors = list(problems(tools))
    if errors:
        sys.exit("\n".join(errors))
    readme = (ROOT / "README.md").read_text()
    readme = fill(fill(readme, "latest", latest(tools)), "months", months(tools))
    files = {"README.md": readme, "assets/year.svg": picture(tools), "assets/preview.svg": picture(tools, 640)}
    for m in range(1, 13):
        files[f"calendar/{m:02}-{f'{datetime.date(START.year, m, 1):%B}'.lower()}.md"] = month_page(m, tools)
    for name, content in files.items():
        f = ROOT / name
        if check and (not f.is_file() or f.read_text() != content):
            errors.append(f"{name} is out of date, run scripts/build.py")
        elif not check:
            f.write_text(content)
    errors += broken_links()
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(tools)} of {DAYS} days have a tool, everything fits together.")


if __name__ == "__main__":
    main()
