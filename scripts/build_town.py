"""Generate the Day/Night adaptive animated HOR1ZON Town showcase SVG and Horizon Banner SVG.

Reads real pixel-art PNG assets from ../personal-site/public/assets and embeds them
as crisp pixelated data URIs with native SVG SMIL animation and prefers-color-scheme
day/night switching (zero JS, 100% GitHub README compatible).

Usage:
    python scripts/build_town.py
"""
from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

PERSONAL_SITE_ASSETS = ROOT.parent / "personal-site" / "public" / "assets"
WORLD_EXT = PERSONAL_SITE_ASSETS / "world" / "ext"
PERSONAS = PERSONAL_SITE_ASSETS / "personas"


def b64_png(path: Path) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{data}"


def build_banner() -> None:
    """Build a crisp Day/Night adaptive HOR1ZON pixel-horizon banner (1200x185)."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="185" viewBox="0 0 1200 185" role="img" aria-label="Hi, I'm Horizon — Welcome to HOR1ZON Town">
  <defs>
    <linearGradient id="sky-day" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1d4ed8"/>
      <stop offset="48%" stop-color="#0ea5e9"/>
      <stop offset="85%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#fbbf24"/>
    </linearGradient>
    <linearGradient id="sky-night" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090d1e"/>
      <stop offset="45%" stop-color="#172554"/>
      <stop offset="80%" stop-color="#0f4c75"/>
      <stop offset="100%" stop-color="#1e1b4b"/>
    </linearGradient>
    <linearGradient id="horizon-glow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="30%" stop-color="#38bdf8" stop-opacity="0.75"/>
      <stop offset="50%" stop-color="#a78bfa" stop-opacity="0.9"/>
      <stop offset="70%" stop-color="#34d399" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="banner-clip">
      <rect width="1200" height="185" rx="14"/>
    </clipPath>
  </defs>
  <style>
    .bg-day { display: inline; }
    .bg-night { display: none; }
    .stars { display: none; }
    .clouds { display: inline; }
    .hill-back { fill: #0369a1; opacity: 0.35; }
    .hill-front { fill: #0c4a6e; opacity: 0.45; }
    .title {
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Arial, sans-serif;
      font-weight: 800;
      font-size: 46px;
      fill: #ffffff;
      letter-spacing: 1px;
    }
    .subtitle {
      font-family: Menlo, Consolas, 'Courier New', monospace;
      font-weight: 600;
      font-size: 14px;
      fill: #e0f2fe;
      letter-spacing: 3px;
    }
    .badge-bg { fill: rgba(15, 23, 42, 0.28); stroke: rgba(255, 255, 255, 0.32); }
    .badge-txt {
      font-family: Menlo, Consolas, monospace;
      font-size: 11px;
      fill: #f8fafc;
      letter-spacing: 1.5px;
    }
    @media (prefers-color-scheme: dark) {
      .bg-day { display: none; }
      .bg-night { display: inline; }
      .stars { display: inline; }
      .clouds { display: none; }
      .hill-back { fill: #1e293b; opacity: 0.65; }
      .hill-front { fill: #0f172a; opacity: 0.85; }
      .subtitle { fill: #7dd3fc; }
      .badge-bg { fill: rgba(15, 23, 42, 0.55); stroke: rgba(125, 211, 252, 0.35); }
    }
    @media (prefers-reduced-motion: reduce) {
      .anim { display: none; }
    }
  </style>

  <g clip-path="url(#banner-clip)">
    <rect class="bg-day" width="1200" height="185" fill="url(#sky-day)"/>
    <rect class="bg-night" width="1200" height="185" fill="url(#sky-night)"/>

    <!-- Daytime pixel clouds -->
    <g class="clouds" fill="#ffffff" opacity="0.28">
      <g>
        <animateTransform attributeName="transform" type="translate" values="-120 0;1260 0" dur="38s" repeatCount="indefinite"/>
        <rect x="60" y="30" width="54" height="12" rx="2"/>
        <rect x="74" y="20" width="28" height="12" rx="2"/>
        <rect x="420" y="44" width="66" height="12" rx="2"/>
        <rect x="436" y="34" width="34" height="12" rx="2"/>
        <rect x="860" y="26" width="58" height="12" rx="2"/>
        <rect x="876" y="16" width="26" height="12" rx="2"/>
      </g>
    </g>

    <!-- Nighttime twinkling pixel stars -->
    <g class="stars" fill="#e0f2fe">
      <rect x="82" y="26" width="3" height="3"><animate attributeName="opacity" values="0.2;1;0.2" dur="2.8s" repeatCount="indefinite"/></rect>
      <rect x="195" y="48" width="2" height="2"><animate attributeName="opacity" values="0.9;0.2;0.9" dur="3.4s" repeatCount="indefinite"/></rect>
      <rect x="310" y="22" width="3" height="3"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.2s" repeatCount="indefinite"/></rect>
      <rect x="455" y="34" width="2" height="2"><animate attributeName="opacity" values="0.8;0.1;0.8" dur="4.1s" repeatCount="indefinite"/></rect>
      <rect x="740" y="24" width="3" height="3"><animate attributeName="opacity" values="0.2;1;0.2" dur="3.1s" repeatCount="indefinite"/></rect>
      <rect x="880" y="42" width="2" height="2"><animate attributeName="opacity" values="1;0.2;1" dur="2.6s" repeatCount="indefinite"/></rect>
      <rect x="1020" y="28" width="3" height="3"><animate attributeName="opacity" values="0.3;0.95;0.3" dur="3.7s" repeatCount="indefinite"/></rect>
      <rect x="1125" y="54" width="2" height="2"><animate attributeName="opacity" values="0.9;0.25;0.9" dur="2.9s" repeatCount="indefinite"/></rect>
      <!-- Pixel crescent moon -->
      <circle cx="1095" cy="44" r="14" fill="#fef08a" opacity="0.9"/>
      <circle cx="1102" cy="40" r="12" fill="#172554"/>
    </g>

    <!-- Stepped pixel-art horizon silhouettes -->
    <path class="hill-back" d="M0 185 V142 H90 V132 H170 V124 H250 V134 H360 V142 H510 V130 H620 V120 H710 V132 H840 V140 H960 V126 H1080 V136 H1200 V185 Z"/>
    <path class="hill-front" d="M0 185 V158 H120 V150 H210 V158 H340 V162 H480 V152 H590 V146 H670 V156 H810 V162 H950 V150 H1060 V158 H1200 V185 Z"/>

    <!-- Glowing horizon scanline -->
    <rect x="0" y="157" width="1200" height="2" fill="url(#horizon-glow)"/>

    <!-- Pixel town badge pill -->
    <rect class="badge-bg" x="498" y="22" width="204" height="24" rx="12" stroke-width="1"/>
    <circle cx="515" cy="34" r="3.5" fill="#4ade80">
      <animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text class="badge-txt" x="606" y="38" text-anchor="middle">HOR1ZON TOWN · ONLINE</text>

    <!-- Main Greeting -->
    <text class="title" x="600" y="96" text-anchor="middle">Hi, I'm Horizon</text>
    <text class="subtitle" x="600" y="130" text-anchor="middle">AI ENGINEERING · INDIE TOOLS · ELECTRONIC INFO · DEUTSCH A2→C1</text>
  </g>
</svg>
"""
    (ASSETS / "banner-horizon.svg").write_text(svg, encoding="utf-8")
    print("Built assets/banner-horizon.svg")


def build_town() -> None:
    """Build the 480x456 Day/Night animated HOR1ZON Town miniature scene SVG."""
    img_grass = b64_png(WORLD_EXT / "tile-grass.png")
    img_plaza = b64_png(WORLD_EXT / "tile-plaza.png")
    img_home = b64_png(WORLD_EXT / "building-home.png")
    img_dev = b64_png(WORLD_EXT / "building-developer.png")
    img_german = b64_png(WORLD_EXT / "building-german.png")
    img_court = b64_png(WORLD_EXT / "court-full.png")
    img_tree_apple = b64_png(WORLD_EXT / "tree-apple.png")
    img_tree_autumn = b64_png(WORLD_EXT / "tree-autumn.png")
    img_lamp = b64_png(WORLD_EXT / "lamp.png")
    img_bench = b64_png(WORLD_EXT / "bench.png")
    img_bush = b64_png(WORLD_EXT / "bush-flower.png")
    img_flower = b64_png(WORLD_EXT / "flower-pink.png")
    img_mailbox = b64_png(WORLD_EXT / "mailbox.png")
    img_ball = b64_png(WORLD_EXT / "basketball.png")
    img_daily = b64_png(PERSONAS / "daily.png")
    img_referee = b64_png(PERSONAS / "referee.png")

    # 12s walking cycle:
    # 0.00 -> 0.40 (0s..4.8s): walk right from x=58 to x=226 (facing right, row 1 frames 0..5)
    # 0.40 -> 0.52 (4.8s..6.24s): idle facing down at x=226 (row 0 frames 18..23)
    # 0.52 -> 0.92 (6.24s..11.04s): walk left from x=226 to x=58 (facing left, row 1 frames 12..17)
    # 0.92 -> 1.00 (11.04s..12s): idle facing down at x=58 (row 0 frames 18..23)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="480" height="456" viewBox="0 0 480 456" role="img" aria-labelledby="town-title town-desc">
  <title id="town-title">HOR1ZON Town — Interactive Pixel World Preview</title>
  <desc id="town-desc">Day and night adaptive pixel-art preview of HOR1ZON Town featuring Home, Dev Studio, Deutsch House, and Basketball Court. Click to enter the live interactive town.</desc>
  <defs>
    <clipPath id="scene-clip">
      <rect x="0" y="0" width="480" height="456" rx="12"/>
    </clipPath>
    <clipPath id="court-clip">
      <rect x="242" y="284" width="224" height="128" rx="6"/>
    </clipPath>

    <pattern id="pat-grass" width="16" height="16" patternUnits="userSpaceOnUse">
      <image href="{img_grass}" width="16" height="16" style="image-rendering:pixelated"/>
    </pattern>
    <pattern id="pat-plaza" width="16" height="16" patternUnits="userSpaceOnUse">
      <image href="{img_plaza}" width="16" height="16" style="image-rendering:pixelated"/>
    </pattern>

    <linearGradient id="day-sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="65%" stop-color="#7dd3fc"/>
      <stop offset="100%" stop-color="#bae6fd"/>
    </linearGradient>
    <linearGradient id="night-sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#070b1a"/>
      <stop offset="60%" stop-color="#111b3a"/>
      <stop offset="100%" stop-color="#1e2952"/>
    </linearGradient>
    <radialGradient id="lamp-halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fef08a" stop-opacity="0.88"/>
      <stop offset="45%" stop-color="#fbbf24" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#fbbf24" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="win-warm" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fde68a" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="win-cyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#0284c7" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <style>
    .px {{ image-rendering: pixelated; image-rendering: crisp-edges; }}
    .day-only {{ display: inline; }}
    .night-only {{ display: none; }}
    .night-tint {{ opacity: 0; }}
    .lamp-glow {{ opacity: 0; }}
    .win-glow {{ opacity: 0; }}
    .hud-bg {{ fill: rgba(255, 255, 255, 0.86); stroke: rgba(15, 23, 42, 0.16); }}
    .hud-txt {{ font-family: Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; fill: #0f172a; letter-spacing: 0.8px; }}
    .sign-bg {{ fill: rgba(15, 23, 42, 0.78); stroke: rgba(255, 255, 255, 0.28); }}
    .sign-txt {{ font-family: Menlo, Consolas, monospace; font-size: 9px; font-weight: 700; fill: #f8fafc; letter-spacing: 0.6px; }}
    .bubble-bg {{ fill: #fffdf7; stroke: #334155; stroke-width: 1.5; }}
    .bubble-txt {{ font-family: Menlo, Consolas, 'PingFang SC', sans-serif; font-size: 10.5px; font-weight: 700; fill: #1e293b; }}
    .cta-bar {{ fill: #0f172a; }}
    .cta-accent {{ fill: #38bdf8; }}
    .cta-main {{ font-family: Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; fill: #f8fafc; letter-spacing: 0.8px; }}
    .cta-url {{ font-family: Menlo, Consolas, monospace; font-size: 10px; fill: #7dd3fc; }}
    .frame-border {{ fill: none; stroke: #cbd5e1; stroke-width: 1.5; }}

    @media (prefers-color-scheme: dark) {{
      .day-only {{ display: none; }}
      .night-only {{ display: inline; }}
      .night-tint {{ opacity: 0.44; }}
      .lamp-glow {{ opacity: 1; }}
      .win-glow {{ opacity: 0.88; }}
      .hud-bg {{ fill: rgba(15, 23, 42, 0.82); stroke: rgba(125, 211, 252, 0.35); }}
      .hud-txt {{ fill: #e2e8f0; }}
      .bubble-bg {{ fill: #0f172a; stroke: #38bdf8; }}
      .bubble-txt {{ fill: #e2e8f0; }}
      .cta-bar {{ fill: #0b1120; }}
      .frame-border {{ stroke: #334155; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .anim-walk {{ display: none; }}
      .static-hero {{ display: inline; }}
    }}
  </style>

  <g clip-path="url(#scene-clip)">
    <!-- 1. Sky backdrop (Day vs Night) -->
    <rect class="day-only" x="0" y="0" width="480" height="96" fill="url(#day-sky)"/>
    <rect class="night-only" x="0" y="0" width="480" height="96" fill="url(#night-sky)"/>

    <!-- Daytime sun & drifting pixel clouds -->
    <g class="day-only">
      <circle cx="434" cy="30" r="14" fill="#fef08a"/>
      <circle cx="434" cy="30" r="20" fill="#fde047" opacity="0.28"/>
      <g fill="#ffffff" opacity="0.88">
        <animateTransform attributeName="transform" type="translate" values="-80 0;520 0" dur="28s" repeatCount="indefinite"/>
        <rect x="20" y="24" width="42" height="10" rx="2"/>
        <rect x="30" y="16" width="22" height="10" rx="2"/>
        <rect x="230" y="34" width="52" height="10" rx="2"/>
        <rect x="242" y="26" width="26" height="10" rx="2"/>
      </g>
    </g>

    <!-- Nighttime crescent moon & twinkling stars -->
    <g class="night-only">
      <circle cx="436" cy="28" r="12" fill="#fef08a"/>
      <circle cx="442" cy="24" r="10" fill="#111b3a"/>
      <g fill="#e0f2fe">
        <rect x="38" y="18" width="2.5" height="2.5"><animate attributeName="opacity" values="0.2;1;0.2" dur="2.6s" repeatCount="indefinite"/></rect>
        <rect x="112" y="34" width="2" height="2"><animate attributeName="opacity" values="0.9;0.2;0.9" dur="3.2s" repeatCount="indefinite"/></rect>
        <rect x="192" y="16" width="2.5" height="2.5"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.1s" repeatCount="indefinite"/></rect>
        <rect x="268" y="28" width="2" height="2"><animate attributeName="opacity" values="1;0.15;1" dur="3.7s" repeatCount="indefinite"/></rect>
        <rect x="336" y="14" width="2.5" height="2.5"><animate attributeName="opacity" values="0.2;0.95;0.2" dur="2.9s" repeatCount="indefinite"/></rect>
        <rect x="392" y="38" width="2" height="2"><animate attributeName="opacity" values="0.85;0.2;0.85" dur="2.4s" repeatCount="indefinite"/></rect>
      </g>
    </g>

    <!-- 2. Town Grass Ground & Stone Avenue -->
    <rect x="0" y="92" width="480" height="324" fill="url(#pat-grass)"/>
    <!-- Subtle grass horizon edge -->
    <rect x="0" y="92" width="480" height="4" fill="#2d6a4f" opacity="0.45"/>

    <!-- Stone Plaza Main Road (horizontal) + Building Walkways -->
    <rect x="0" y="246" width="480" height="36" fill="url(#pat-plaza)"/>
    <rect x="0" y="245" width="480" height="2" fill="#475569" opacity="0.35"/>
    <rect x="0" y="282" width="480" height="2" fill="#475569" opacity="0.35"/>
    <!-- Vertical door walkways -->
    <rect x="52" y="218" width="24" height="30" fill="url(#pat-plaza)"/>
    <rect x="184" y="218" width="24" height="30" fill="url(#pat-plaza)"/>
    <rect x="320" y="218" width="24" height="30" fill="url(#pat-plaza)"/>
    <rect x="216" y="282" width="28" height="42" fill="url(#pat-plaza)"/>

    <!-- 3. Landmark Pixel Buildings (North Row) -->
    <!-- Background trees framing town edges -->
    <image class="px" href="{img_tree_apple}" x="-16" y="138" width="54" height="68"/>
    <image class="px" href="{img_tree_autumn}" x="430" y="136" width="54" height="68"/>

    <!-- Building 1: Horizon's Home -->
    <image class="px" href="{img_home}" x="24" y="64" width="112" height="162"/>
    <image class="px" href="{img_mailbox}" x="134" y="196" width="14" height="28"/>
    <!-- Building 2: Dev Studio -->
    <image class="px" href="{img_dev}" x="164" y="60" width="112" height="162"/>
    <!-- Building 3: Deutsch House -->
    <image class="px" href="{img_german}" x="304" y="66" width="112" height="162"/>

    <!-- 4. South District: Cozy Park (left) + Outdoor Basketball Court (right) -->
    <image class="px" href="{img_tree_apple}" x="8" y="314" width="56" height="70"/>
    <image class="px" href="{img_bench}" x="76" y="330" width="38" height="38"/>
    <image class="px" href="{img_bush}" x="128" y="338" width="30" height="30"/>
    <image class="px" href="{img_bush}" x="164" y="344" width="28" height="28"/>
    <image class="px" href="{img_flower}" x="62" y="360" width="14" height="28"/>
    <image class="px" href="{img_flower}" x="196" y="356" width="14" height="28"/>
    <image class="px" href="{img_tree_autumn}" x="12" y="366" width="50" height="62"/>

    <!-- Basketball Court -->
    <g clip-path="url(#court-clip)">
      <image class="px" href="{img_court}" x="244" y="286" width="220" height="128"/>
    </g>
    <rect x="242" y="284" width="224" height="128" rx="6" fill="none" stroke="#334155" stroke-opacity="0.45" stroke-width="1.5"/>

    <!-- Referee Sprite standing courtside (idle breathing frames) -->
    <svg x="252" y="328" width="24" height="48" viewBox="0 0 16 32" overflow="hidden">
      <image class="px" href="{img_referee}" width="384" height="192" y="0">
        <animate attributeName="x" values="0;-16;-32;-48;-64;-80" calcMode="discrete" dur="1.4s" repeatCount="indefinite"/>
      </image>
    </svg>

    <!-- Bouncing Pixel Basketball on the Court -->
    <g>
      <ellipse cx="354" cy="358" rx="8" ry="3" fill="#0f172a" opacity="0.35">
        <animate attributeName="rx" values="8;4;8" dur="0.9s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.38;0.14;0.38" dur="0.9s" repeatCount="indefinite"/>
      </ellipse>
      <image class="px" href="{img_ball}" x="346" y="340" width="16" height="16">
        <animate attributeName="y" values="342;322;342" keyTimes="0;0.5;1" calcMode="spline" keySplines="0.2 0.7 0.4 1;0.6 0 0.8 0.3" dur="0.9s" repeatCount="indefinite"/>
      </image>
    </g>

    <!-- Streetlamps along the Avenue -->
    <image class="px" href="{img_lamp}" x="142" y="218" width="24" height="48"/>
    <image class="px" href="{img_lamp}" x="282" y="218" width="24" height="48"/>
    <image class="px" href="{img_lamp}" x="202" y="288" width="24" height="48"/>

    <!-- 5. Animated Walking Horizon Character along Main Avenue -->
    <g class="anim-walk">
      <animateTransform attributeName="transform" type="translate"
        values="54 228; 226 228; 226 228; 54 228; 54 228"
        keyTimes="0; 0.40; 0.52; 0.92; 1"
        dur="12s" repeatCount="indefinite"/>
      <!-- Soft shadow under feet -->
      <ellipse cx="14" cy="52" rx="10" ry="3.5" fill="#0f172a" opacity="0.32"/>

      <!-- Phase 1: Walking Right (0 -> 0.40) -->
      <g opacity="1">
        <animate attributeName="opacity" values="1;0;0;0;1" keyTimes="0;0.40;0.52;0.92;1" calcMode="discrete" dur="12s" repeatCount="indefinite"/>
        <svg x="0" y="0" width="28" height="56" viewBox="0 0 16 32" overflow="hidden">
          <image class="px" href="{img_daily}" width="384" height="192" y="-32">
            <animate attributeName="x" values="0;-16;-32;-48;-64;-80" calcMode="discrete" dur="0.72s" repeatCount="indefinite"/>
          </image>
        </svg>
      </g>

      <!-- Phase 2: Idle Facing Front (0.40 -> 0.52 & 0.92 -> 1.00) -->
      <g opacity="0">
        <animate attributeName="opacity" values="0;1;0;1;0" keyTimes="0;0.40;0.52;0.92;1" calcMode="discrete" dur="12s" repeatCount="indefinite"/>
        <svg x="0" y="0" width="28" height="56" viewBox="0 0 16 32" overflow="hidden">
          <image class="px" href="{img_daily}" width="384" height="192" y="0">
            <animate attributeName="x" values="-288;-304;-320;-336;-352;-368" calcMode="discrete" dur="1.1s" repeatCount="indefinite"/>
          </image>
        </svg>
      </g>

      <!-- Phase 3: Walking Left (0.52 -> 0.92) -->
      <g opacity="0">
        <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.40;0.52;0.92;1" calcMode="discrete" dur="12s" repeatCount="indefinite"/>
        <svg x="0" y="0" width="28" height="56" viewBox="0 0 16 32" overflow="hidden">
          <image class="px" href="{img_daily}" width="384" height="192" y="-32">
            <animate attributeName="x" values="-192;-208;-224;-240;-256;-272" calcMode="discrete" dur="0.72s" repeatCount="indefinite"/>
          </image>
        </svg>
      </g>
    </g>

    <!-- 6. Nighttime Moonlit Tint + Warm Window & Streetlamp Glows (auto in Dark Mode!) -->
    <rect class="night-tint" x="0" y="92" width="480" height="324" fill="#09122b"/>

    <!-- Window Lights (turn on automatically in Dark Mode) -->
    <g class="win-glow">
      <!-- Home warm windows -->
      <rect x="62" y="140" width="21" height="10" rx="1" fill="#fde68a" opacity="0.82"/>
      <circle cx="72" cy="145" r="24" fill="url(#win-warm)"/>
      <rect x="75" y="182" width="22" height="10" rx="1" fill="#fde68a" opacity="0.82"/>
      <!-- Dev Studio cyan monitor windows -->
      <rect x="202" y="136" width="21" height="10" rx="1" fill="#7dd3fc" opacity="0.85"/>
      <circle cx="212" cy="141" r="26" fill="url(#win-cyan)"/>
      <rect x="215" y="178" width="22" height="10" rx="1" fill="#7dd3fc" opacity="0.85"/>
      <!-- Deutsch House warm study light -->
      <rect x="342" y="142" width="21" height="10" rx="1" fill="#fde68a" opacity="0.82"/>
      <circle cx="352" cy="147" r="22" fill="url(#win-warm)"/>
    </g>

    <!-- Streetlamp Halos (turn on in Dark Mode) -->
    <g class="lamp-glow">
      <circle cx="158" cy="234" r="32" fill="url(#lamp-halo)">
        <animate attributeName="opacity" values="0.82;1;0.86;0.96;0.82" dur="4s" repeatCount="indefinite"/>
      </circle>
      <circle cx="298" cy="234" r="32" fill="url(#lamp-halo)">
        <animate attributeName="opacity" values="0.92;0.78;1;0.85;0.92" dur="4.5s" repeatCount="indefinite"/>
      </circle>
      <circle cx="218" cy="304" r="30" fill="url(#lamp-halo)">
        <animate attributeName="opacity" values="0.85;0.98;0.8;0.94;0.85" dur="3.8s" repeatCount="indefinite"/>
      </circle>
    </g>

    <!-- 7. Building Name Signposts -->
    <g>
      <rect class="sign-bg" x="50" y="216" width="54" height="16" rx="4" stroke-width="0.8"/>
      <text class="sign-txt" x="77" y="227" text-anchor="middle">HOME</text>

      <rect class="sign-bg" x="178" y="216" width="84" height="16" rx="4" stroke-width="0.8"/>
      <text class="sign-txt" x="220" y="227" text-anchor="middle">DEV STUDIO</text>

      <rect class="sign-bg" x="322" y="216" width="76" height="16" rx="4" stroke-width="0.8"/>
      <text class="sign-txt" x="360" y="227" text-anchor="middle">DEUTSCH</text>

      <rect class="sign-bg" x="386" y="390" width="72" height="16" rx="4" stroke-width="0.8"/>
      <text class="sign-txt" x="422" y="401" text-anchor="middle">COURT</text>
    </g>

    <!-- 8. Top-Left HUD & Rotating RPG Dialogue Pill -->
    <rect class="hud-bg" x="12" y="12" width="122" height="24" rx="12" stroke-width="1"/>
    <circle cx="25" cy="24" r="3.5" fill="#22c55e">
      <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text class="hud-txt" x="35" y="27.5">HOR1ZON TOWN</text>

    <!-- Rotating Dialogue Box (Bottom-Left Park Overlay) -->
    <g transform="translate(12, 376)">
      <rect class="bubble-bg" x="0" y="0" width="222" height="30" rx="8"/>
      <text class="bubble-txt" x="12" y="19" opacity="1">
        <animate attributeName="opacity" values="1;1;0;0;0;0;0;0" keyTimes="0;0.23;0.25;0.48;0.50;0.73;0.75;1" dur="12s" repeatCount="indefinite"/>
        Welcome to HOR1ZON Town!
      </text>
      <text class="bubble-txt" x="12" y="19" opacity="0">
        <animate attributeName="opacity" values="0;0;1;1;0;0;0;0" keyTimes="0;0.24;0.26;0.48;0.50;0.73;0.75;1" dur="12s" repeatCount="indefinite"/>
        Building AI &amp; Indie Tools
      </text>
      <text class="bubble-txt" x="12" y="19" opacity="0">
        <animate attributeName="opacity" values="0;0;0;0;1;1;0;0" keyTimes="0;0.24;0.26;0.49;0.51;0.73;0.75;1" dur="12s" repeatCount="indefinite"/>
        Deutsch A2→C1 · Court · Rap
      </text>
      <text class="bubble-txt" x="12" y="19" opacity="0">
        <animate attributeName="opacity" values="0;0;0;0;0;0;1;1" keyTimes="0;0.24;0.26;0.49;0.51;0.74;0.76;1" dur="12s" repeatCount="indefinite"/>
        Click to enter live world →
      </text>
    </g>

    <!-- 9. Bottom RPG Status & Click-to-Enter CTA Bar -->
    <rect class="cta-bar" x="0" y="416" width="480" height="40"/>
    <rect class="cta-accent" x="0" y="416" width="480" height="1.5" opacity="0.7"/>
    <text class="cta-main" x="16" y="440">▶ ENTER HOR1ZON TOWN</text>
    <rect x="172" y="431" width="6" height="10" fill="#38bdf8">
      <animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/>
    </rect>
    <text class="cta-url" x="464" y="440" text-anchor="end">profile.horizon7301.workers.dev ↗</text>
  </g>

  <rect class="frame-border" x="0.75" y="0.75" width="478.5" height="454.5" rx="12"/>
</svg>
"""
    out = ASSETS / "hor1zon-town.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"Built {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    build_banner()
    build_town()
