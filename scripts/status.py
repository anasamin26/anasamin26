"""Rewrites assets/status.svg. Run daily by .github/workflows/status.yml."""
from datetime import date, datetime, timezone, timedelta
from pathlib import Path
from xml.sax.saxutils import escape

START = date(2022, 6, 1)  # first day shipping production code
LAHORE = timezone(timedelta(hours=5))

NOW_LINES = [
    "teaching an agent to say \"I don't know\"",
    "reading a long trace to find one bad tool call",
    "arguing with a YAML file",
    "writing evals for the evals",
    "making an MCP server a little less chatty",
    "deleting code, the best feature this week",
    "rubber-ducking with an LLM that talks back",
    "turning a flaky prompt into a boring one",
    "adding one more approval step, just in case",
    "naming things, still the hardest part",
    "shipping a small fix nobody will notice",
    "giving an agent a tool and watching what it does",
]


def main() -> None:
    now = datetime.now(LAHORE)
    today = now.date()
    months = (today.year - START.year) * 12 + (today.month - START.month)
    years, rem = divmod(months, 12)
    uptime = f"{years}y {rem}m"
    line = NOW_LINES[today.toordinal() % len(NOW_LINES)]
    stamp = today.strftime("%a %d %b %Y")
    bar = min(int(months / 120 * 30), 30)
    filled = "█" * bar + "░" * (30 - bar)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 150" width="900" height="150" role="img" aria-label="Status. Uptime {uptime}. Currently: {escape(line)}. Updated {stamp}.">
  <style>
    .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace}}
    .dim{{fill:#6e7681;font-size:13px}}
    .k{{fill:#7ee787;font-size:15px}}
    .v{{fill:#c9d1d9;font-size:15px}}
    .bar{{fill:#d2a8ff;font-size:15px;letter-spacing:-1px}}
    .pulse{{animation:pulse 2s ease-in-out infinite}}
    @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
    .type{{animation:type 2.2s steps(40) backwards}}
    @keyframes type{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
  </style>
  <rect width="900" height="150" rx="14" fill="#0d1117"/>
  <rect x="1" y="1" width="898" height="148" rx="14" fill="none" stroke="#30363d" stroke-width="1.5"/>
  <g class="mono">
    <text x="40" y="34" class="dim">status --live</text>
    <circle cx="772" cy="29" r="4" fill="#7ee787" class="pulse"/>
    <text x="784" y="34" class="dim">{stamp[4:]}</text>
    <text x="40" y="74"><tspan class="k">uptime</tspan><tspan x="160" class="v">{uptime} shipping code</tspan></text>
    <text x="430" y="74" class="bar">{filled}</text>
    <text x="40" y="112" class="type"><tspan class="k">currently</tspan><tspan x="160" class="v">{escape(line)}</tspan></text>
  </g>
</svg>
'''
    out = Path(__file__).resolve().parent.parent / "assets" / "status.svg"
    out.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
