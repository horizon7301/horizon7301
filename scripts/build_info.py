"""Generate the adaptive transparent right-side info/skills panel and circular
social connection icons for Horizon's GitHub Profile.

Usage:
    python scripts/build_info.py
"""
from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
CONNECT = ASSETS / "connect"
CONNECT.mkdir(parents=True, exist_ok=True)


def build_info_skills() -> None:
    """Transparent local info + toolkit pills panel with Light/Dark adaptation."""
    body = [
        "<style>"
        "text{font-family:'Segoe UI',Arial,'PingFang SC','Microsoft YaHei',sans-serif;fill:#1e293b}"
        ".label{font-family:Menlo,Consolas,monospace;fill:#64748b}"
        ".pill-bg{fill:#38bdf8;fill-opacity:.09;stroke:#38bdf8;stroke-opacity:.48}"
        ".pill-txt{font-family:Menlo,Consolas,sans-serif;font-size:12px;fill:#0f172a}"
        "@media(prefers-color-scheme:dark){"
        "text{fill:#e2e8f0}"
        ".label{fill:#94a3b8}"
        ".pill-bg{fill:#38bdf8;fill-opacity:.11;stroke:#7dd3fc;stroke-opacity:.42}"
        ".pill-txt{fill:#e2e8f0}"
        "}"
        "</style>"
    ]

    info_rows = [
        (24, "focus", "AI Engineering · Bots · Indie Apps"),
        (56, "stack", "Python · TypeScript · SQL · Astro"),
        (88, "world", "HOR1ZON Town · Deutsch A2→C1 · Rap"),
    ]
    for y, k, v in info_rows:
        body.append(
            f'<text x="16" y="{y}" class="label" font-size="13">{escape(k)}</text>'
            f'<text x="108" y="{y}" font-size="15.5">{escape(v)}</text>'
        )

    body.append(
        '<text x="16" y="126" class="label" font-size="11.5" letter-spacing="2">CORE TOOLKIT</text>'
    )

    tag_rows = [
        ["Python", "TypeScript", "SQL / SQLite", "Astro", "Phaser"],
        ["LLM Workflows", "GitHub Actions", "WeChat Cloud", "Docker"],
        ["Bun", "Express", "Prisma", "Freqtrade", "Git"],
    ]
    for r_idx, tags in enumerate(tag_rows):
        x = 16.0
        y = 142 + r_idx * 40
        for tag in tags:
            w = 24 + len(tag) * 7.6
            body.append(
                f'<rect class="pill-bg" x="{x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="14"/>'
                f'<text class="pill-txt" x="{x + w / 2:.1f}" y="{y + 18}" text-anchor="middle">{escape(tag)}</text>'
            )
            x += w + 9

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="650" height="266" '
        'viewBox="0 0 650 266" role="img" aria-label="Horizon focus and core toolkit">'
        + "".join(body)
        + "</svg>"
    )
    (ASSETS / "info-skills.svg").write_text(svg, encoding="utf-8")
    print("Built assets/info-skills.svg")


def build_connect_buttons() -> None:
    """Build 6 unified circular icon buttons for the Hero contact bar."""
    icons = [
        (
            "town",
            "像素小镇",
            "#0ea5e9",
            '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5.5v-6h-5v6H4a1 1 0 0 1-1-1v-9.5z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>'
            '<circle cx="12" cy="9.2" r="1.4" fill="currentColor"/>',
        ),
        (
            "github",
            "GitHub",
            "#0f172a",
            '<path d="M12 .5C5.37.5 0 5.78 0 12.29c0 5.21 3.44 9.63 8.21 11.19.6.11.82-.26.82-.57v-2.02c-3.34.71-4.04-1.58-4.04-1.58-.55-1.36-1.33-1.72-1.33-1.72-1.09-.73.08-.72.08-.72 1.2.08 1.84 1.21 1.84 1.21 1.07 1.8 2.81 1.28 3.49.98.11-.76.42-1.28.76-1.57-2.66-.3-5.47-1.31-5.47-5.82 0-1.29.47-2.34 1.24-3.16-.12-.3-.54-1.5.12-3.12 0 0 1.01-.32 3.3 1.21a11.7 11.7 0 0 1 6 0c2.29-1.53 3.3-1.21 3.3-1.21.66 1.62.24 2.82.12 3.12.77.82 1.24 1.87 1.24 3.16 0 4.52-2.81 5.52-5.49 5.81.43.37.81 1.09.81 2.2v3.26c0 .32.22.69.83.57 4.76-1.56 8.2-5.98 8.2-11.19C24 5.78 18.63.5 12 .5z"/>',
        ),
        (
            "x",
            "X / Twitter",
            "#0f172a",
            '<path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>',
        ),
        (
            "discord",
            "Discord",
            "#5865F2",
            '<path d="M20.32 4.37a19.8 19.8 0 0 0-4.89-1.52.07.07 0 0 0-.08.04c-.21.38-.44.87-.61 1.25a18.3 18.3 0 0 0-5.49 0 12.6 12.6 0 0 0-.62-1.25.08.08 0 0 0-.08-.04 19.7 19.7 0 0 0-4.89 1.52.07.07 0 0 0-.03.03C.53 9.05-.32 13.58.1 18.06a.08.08 0 0 0 .03.05 19.9 19.9 0 0 0 5.99 3.03.08.08 0 0 0 .08-.03c.46-.63.87-1.3 1.22-2a.08.08 0 0 0-.04-.11 13.1 13.1 0 0 1-1.87-.89.08.08 0 0 1-.01-.13c.13-.09.25-.19.37-.29a.07.07 0 0 1 .08-.01c3.93 1.79 8.18 1.79 12.06 0a.07.07 0 0 1 .08.01c.12.1.25.2.37.29a.08.08 0 0 1-.01.13 12.3 12.3 0 0 1-1.87.89.08.08 0 0 0-.04.11c.36.7.77 1.37 1.22 2a.08.08 0 0 0 .08.03 19.8 19.8 0 0 0 6-3.03.08.08 0 0 0 .03-.05c.5-5.18-.84-9.68-3.55-13.66a.06.06 0 0 0-.03-.03zM8.02 15.33c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.34-.96 2.42-2.16 2.42zm7.97 0c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.34-.95 2.42-2.16 2.42z"/>',
        ),
        (
            "gmail",
            "Gmail",
            "#EA4335",
            '<path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4.2-8 5-8-5V6l8 5 8-5v2.2z"/>',
        ),
        (
            "netease",
            "网易云音乐",
            "#E60026",
            '<path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm3.4 13.7a2.4 2.4 0 1 1-1.6-2.26V8.6l-4.2 1.1v5.1a2.4 2.4 0 1 1-1.6-2.26V8.3a1 1 0 0 1 .74-.96l5.8-1.52A1 1 0 0 1 15.8 6.8v6.64a2.4 2.4 0 0 1-.4 2.26z"/>',
        ),
    ]

    for slug, label, color, path in icons:
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="90" height="90" viewBox="0 0 90 90" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="ring" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#818cf8"/>
    </linearGradient>
  </defs>
  <style>
    .lbl {{ font-family: 'Segoe UI', Arial, 'PingFang SC', sans-serif; font-size: 11px; fill: #475569; }}
    @media (prefers-color-scheme: dark) {{
      .lbl {{ fill: #cbd5e1; }}
    }}
  </style>
  <circle cx="45" cy="33" r="24" fill="#ffffff" stroke="url(#ring)" stroke-width="1.4"/>
  <svg x="33" y="21" width="24" height="24" viewBox="0 0 24 24" fill="{color}" color="{color}">{path}</svg>
  <text class="lbl" x="45" y="78" text-anchor="middle">{escape(label)}</text>
</svg>
"""
        (CONNECT / f"{slug}.svg").write_text(svg, encoding="utf-8")
    print(f"Built {len(icons)} circular connect icons in assets/connect/")


if __name__ == "__main__":
    build_info_skills()
    build_connect_buttons()
