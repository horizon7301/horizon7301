"""Generate unified local rounded SVG badges for Horizon's AI Development Tools
and Familiar LLMs (consistent proportions, zero broken external links).

Usage:
    python scripts/build_badges.py
"""
from __future__ import annotations

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "badges"
OUT.mkdir(parents=True, exist_ok=True)

# Clean, crisp 24x24 white emblems for each AI tool / LLM
ICONS = {
    "claude-code": (
        '<rect x="2.5" y="4" width="19" height="16" rx="3" fill="none" stroke="white" stroke-width="1.8"/>'
        '<path d="M7 10l3 2.5L7 15" fill="none" stroke="white" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'
        '<line x1="12.5" y1="15" x2="17" y2="15" stroke="white" stroke-width="1.9" stroke-linecap="round"/>'
    ),
    "codex": (
        '<path d="M12 2.5 20 7v10l-8 4.5L4 17V7l8-4.5z" fill="none" stroke="white" stroke-width="1.7" stroke-linejoin="round"/>'
        '<path d="M9.5 9.5 7 12l2.5 2.5M14.5 9.5 17 12l-2.5 2.5" fill="none" stroke="white" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "cursor": (
        '<path d="M12 2.5 20.5 7.4v9.2L12 21.5 3.5 16.6V7.4L12 2.5z" fill="none" stroke="white" stroke-width="1.7" stroke-linejoin="round"/>'
        '<path d="M12 2.5v9.5l8.5-4.6M12 12v9.5M12 12 3.5 7.4" fill="none" stroke="white" stroke-width="1.5" stroke-linejoin="round"/>'
        '<polygon points="12,12 19.5,7.8 12,20.3" fill="white" fill-opacity="0.35"/>'
    ),
    "vscode": (
        '<path d="M17.5 1.8 7.6 10.6 2.8 7 1 8v8l1.8 1 4.8-3.6 9.9 8.8 5.5-2.6V4.4l-5.5-2.6zm0 4.9v10.6L10.8 12l6.7-5.3z"/>'
    ),
    "antigravity": (
        '<path d="M12 3 4.8 19.2h3.1l1.6-3.7h5l1.6 3.7h3.1L12 3zm-1.4 9.7L12 9.2l1.4 3.5h-2.8z"/>'
        '<path d="M18.2 3.5c.3 1.4 1.1 2.2 2.5 2.5-1.4.3-2.2 1.1-2.5 2.5-.3-1.4-1.1-2.2-2.5-2.5 1.4-.3 2.2-1.1 2.5-2.5z"/>'
    ),
    "gemini": (
        '<path d="M12 2C12.9 7.5 16.5 11.1 22 12c-5.5.9-9.1 4.5-10 10-.9-5.5-4.5-9.1-10-10 5.5-.9 9.1-4.5 10-10z"/>'
    ),
    "claude": (
        '<path d="M12 2.5v7.2M12 14.3v7.2M2.5 12h7.2M14.3 12h7.2M5.3 5.3l5.1 5.1M13.6 13.6l5.1 5.1M18.7 5.3l-5.1 5.1M10.4 13.6l-5.1 5.1" stroke="white" stroke-width="2.1" stroke-linecap="round"/>'
    ),
    "deepseek": (
        '<path d="M4.5 14.8c0-4.2 3.4-7.6 7.8-7.6 3.5 0 6.1 2 7.2 4.8 1-.3 1.9-.9 2.5-1.8-.2 2.5-1.4 4.2-3.1 5.1-1.3 2.4-3.9 3.7-6.9 3.7-4.3 0-7.5-1.9-7.5-4.2z" fill="white" fill-opacity="0.92"/>'
        '<circle cx="10.2" cy="12.2" r="1.2" fill="#4D6BFE"/>'
    ),
    "chatgpt": (
        '<circle cx="12" cy="12" r="3.2" fill="none" stroke="white" stroke-width="1.7"/>'
        '<circle cx="12" cy="6.2" r="3.4" fill="none" stroke="white" stroke-width="1.6"/>'
        '<circle cx="17" cy="9.1" r="3.4" fill="none" stroke="white" stroke-width="1.6"/>'
        '<circle cx="17" cy="14.9" r="3.4" fill="none" stroke="white" stroke-width="1.6"/>'
        '<circle cx="12" cy="17.8" r="3.4" fill="none" stroke="white" stroke-width="1.6"/>'
        '<circle cx="7" cy="14.9" r="3.4" fill="none" stroke="white" stroke-width="1.6"/>'
        '<circle cx="7" cy="9.1" r="3.4" fill="none" stroke="white" stroke-width="1.6"/>'
    ),
}

BADGES = [
    # AI Development Tools
    ("Claude Code", "claude-code", "#D97757", None),
    ("Codex", "codex", "#18181B", None),
    ("Cursor", "cursor", "#22252A", None),
    ("VS Code", "vscode", "#007ACC", None),
    ("Antigravity", "antigravity", "#2563EB", "#7C3AED"),
    # Familiar LLMs
    ("Gemini", "gemini", "#4285F4", "#6366F1"),
    ("Claude", "claude", "#C96A4B", None),
    ("DeepSeek", "deepseek", "#4D6BFE", None),
    ("ChatGPT", "chatgpt", "#10A37F", None),
]


def main() -> None:
    narrow = set("ijlI1tfr ")
    for label, slug, color1, color2 in BADGES:
        width = 45 + sum(13 if ord(ch) > 127 else (4.8 if ch in narrow else 7.2) for ch in label)
        w_int = int(round(width))
        if color2:
            defs = (
                f'<defs><linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">'
                f'<stop offset="0%" stop-color="{color1}"/>'
                f'<stop offset="100%" stop-color="{color2}"/>'
                f"</linearGradient></defs>"
            )
            fill_attr = 'url(#bg)'
        else:
            defs = ""
            fill_attr = color1

        icon_inner = ICONS[slug]
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_int}" height="32" '
            f'viewBox="0 0 {w_int} 32" role="img" aria-label="{escape(label)}">'
            f"{defs}"
            f'<rect width="{w_int}" height="32" rx="7.5" fill="{fill_attr}"/>'
            f'<svg x="9" y="7" width="18" height="18" viewBox="0 0 24 24" fill="white" color="white">'
            f"{icon_inner}"
            f"</svg>"
            f'<text x="34" y="20.5" fill="white" font-size="12.5" font-weight="600" '
            f'font-family="Segoe UI,Arial,PingFang SC,sans-serif">{escape(label)}</text>'
            f"</svg>"
        )
        (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")

    print(f"Built {len(BADGES)} AI tool & LLM badges in assets/badges/")


if __name__ == "__main__":
    main()
