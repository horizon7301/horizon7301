"""Build terminal chrome headers, subtle gradient dividers, and the 3-column
'Currently Building' adaptive card for Horizon's GitHub Profile.

Usage:
    python scripts/build_frames.py
"""
from __future__ import annotations

from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def build_terminal_headers() -> None:
    headers = [
        ("town-top.svg", "hor1zon.town · live preview", True),
        ("card-top.svg", "~/whoami.sh", False),
    ]
    for filename, label, show_live in headers:
        live_pill = (
            '<circle cx="578" cy="19" r="3" fill="#22c55e">'
            '<animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>'
            "</circle>"
            '<text x="588" y="23" font-size="10" font-family="Menlo,Consolas,monospace" '
            'fill="#22c55e" font-weight="700" letter-spacing="1">LIVE</text>'
            if show_live
            else ""
        )
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="650" height="40" viewBox="0 0 650 40" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="edge" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.75"/>
      <stop offset="50%" stop-color="#818cf8" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.75"/>
    </linearGradient>
    <linearGradient id="wash" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#818cf8" stop-opacity="0.05"/>
    </linearGradient>
  </defs>
  <style>
    .title {{ font-family: Menlo, Consolas, monospace; font-size: 11.5px; fill: #64748b; letter-spacing: 1px; }}
    @media (prefers-color-scheme: dark) {{
      .title {{ fill: #94a3b8; }}
    }}
  </style>
  <rect x="0.75" y="0.75" width="648.5" height="36.5" rx="10" fill="url(#wash)" stroke="url(#edge)"/>
  <circle cx="18" cy="19" r="3.6" fill="#f87171"/>
  <circle cx="31" cy="19" r="3.6" fill="#fbbf24"/>
  <circle cx="44" cy="19" r="3.6" fill="#4ade80"/>
  <text x="325" y="23" text-anchor="middle" class="title">{label}</text>
  {live_pill}
</svg>
"""
        (ASSETS / filename).write_text(svg, encoding="utf-8")
        print(f"Built assets/{filename}")


def build_divider() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="14" viewBox="0 0 1200 14" role="presentation">
  <defs>
    <linearGradient id="line" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="18%" stop-color="#38bdf8" stop-opacity="0.72"/>
      <stop offset="50%" stop-color="#818cf8" stop-opacity="0.92"/>
      <stop offset="82%" stop-color="#34d399" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <path d="M0 7 H1200" stroke="url(#line)" stroke-width="1.6"/>
  <rect x="597" y="4" width="6" height="6" rx="1.5" transform="rotate(45 600 7)" fill="#818cf8"/>
</svg>
"""
    (ASSETS / "section-divider.svg").write_text(svg, encoding="utf-8")
    print("Built assets/section-divider.svg")


def build_currently_building() -> None:
    """Build the Day/Night adaptive 3-column 'Currently Building' card (matches user's selected style, improved for Dark Mode!)."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="960" height="142" viewBox="0 0 960 142" role="img" aria-label="Currently Building: 01 AI &amp; Automation, 02 Indie Products, 03 Deutsch &amp; Music">
  <defs>
    <linearGradient id="card-stroke" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#818cf8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="card-bg-light" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="50%" stop-color="#f0f9ff"/>
      <stop offset="100%" stop-color="#f5f3ff"/>
    </linearGradient>
    <linearGradient id="card-bg-dark" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="50%" stop-color="#111c36"/>
      <stop offset="100%" stop-color="#151933"/>
    </linearGradient>
  </defs>
  <style>
    .bg-light { display: inline; }
    .bg-dark { display: none; }
    .num { font-family: Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; fill: #0284c7; letter-spacing: 1.5px; }
    .head { font-family: 'Segoe UI', Arial, sans-serif; font-size: 17px; font-weight: 700; fill: #0f172a; letter-spacing: 0.6px; }
    .sub { font-family: 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif; font-size: 13px; fill: #475569; }
    .sep { stroke: #cbd5e1; stroke-opacity: 0.7; }
    @media (prefers-color-scheme: dark) {
      .bg-light { display: none; }
      .bg-dark { display: inline; }
      .num { fill: #38bdf8; }
      .head { fill: #f1f5f9; }
      .sub { fill: #94a3b8; }
      .sep { stroke: #334155; stroke-opacity: 0.8; }
    }
  </style>

  <rect class="bg-light" x="1" y="1" width="958" height="140" rx="16" fill="url(#card-bg-light)" stroke="url(#card-stroke)" stroke-width="1.2"/>
  <rect class="bg-dark" x="1" y="1" width="958" height="140" rx="16" fill="url(#card-bg-dark)" stroke="url(#card-stroke)" stroke-width="1.2"/>

  <!-- Column 01 -->
  <text class="num" x="34" y="42">01</text>
  <text class="head" x="34" y="74">AI &amp; AUTOMATION</text>
  <text class="sub" x="34" y="102">LLM 工作流 · 信息雷达 · Agent Harness</text>

  <line class="sep" x1="322" y1="28" x2="322" y2="114" stroke-width="1"/>

  <!-- Column 02 -->
  <text class="num" x="352" y="42">02</text>
  <text class="head" x="352" y="74">INDIE PRODUCTS</text>
  <text class="sub" x="352" y="102">像素小镇官网 · 排班小程序 · 开源迁移</text>

  <line class="sep" x1="642" y1="28" x2="642" y2="114" stroke-width="1"/>

  <!-- Column 03 -->
  <text class="num" x="672" y="42">03</text>
  <text class="head" x="672" y="74">DEUTSCH &amp; MUSIC</text>
  <text class="sub" x="672" y="102">德语 A2→C1 · 篮球执裁 · 独立说唱</text>
</svg>
"""
    (ASSETS / "currently-building.svg").write_text(svg, encoding="utf-8")
    print("Built assets/currently-building.svg")


if __name__ == "__main__":
    build_terminal_headers()
    build_divider()
    build_currently_building()
