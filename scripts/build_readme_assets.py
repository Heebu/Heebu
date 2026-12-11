"""Builds the animated SVGs used by the profile README.

Run:  python scripts/build_readme_assets.py
Everything is plain SVG + CSS/SMIL, so GitHub renders the animations
without any third-party image service.
"""
import os
import random
from html import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "v2")
os.makedirs(OUT, exist_ok=True)

BG = "#070A13"
PANEL = "#0B1020"
LINE = "#1C2540"
CYAN = "#22D3EE"
VIOLET = "#8B5CF6"
LILAC = "#A78BFA"
MINT = "#34D399"
AMBER = "#FBBF24"
PINK = "#F472B6"
TEXT = "#E2E8F0"
MUTED = "#94A3B8"
DIM = "#64748B"

MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', 'Cascadia Code', Consolas, Menlo, monospace"
SANS = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"

REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg.strip() + "\n")
    print("wrote", name)


# --------------------------------------------------------------------------- hero
def hero():
    W, H = 1200, 440
    rnd = random.Random(7)
    particles = []
    for i in range(26):
        x, y = rnd.randint(20, W - 20), rnd.randint(30, 300)
        r = rnd.choice([1, 1.2, 1.5, 2])
        c = rnd.choice([CYAN, LILAC, MINT, TEXT])
        d = rnd.uniform(5, 11)
        delay = -rnd.uniform(0, 10)
        particles.append(
            f'<circle class="p" cx="{x}" cy="{y}" r="{r}" fill="{c}" '
            f'style="animation-duration:{d:.1f}s;animation-delay:{delay:.1f}s"/>'
        )

    # perspective floor
    vx, horizon = W / 2, 300
    verticals = []
    for xb in range(-1200, 2401, 100):
        xt = vx + (xb - vx) * 0.12
        verticals.append(f'<line x1="{xt:.1f}" y1="{horizon}" x2="{xb}" y2="{H}"/>')
    horizontals = "".join(
        f'<line x1="0" y1="{horizon + k * 16}" x2="{W}" y2="{horizon + k * 16}"/>' for k in range(-1, 10)
    )

    roles = [
        "building cross-platform products: mobile, web and backend",
        "authoring flart, a Flutter-style web framework in pure Dart",
        "engineering offline-first, peer-to-peer networking",
        "shipping full-stack Dart, end to end",
    ]
    role_nodes = "".join(
        f'<text class="role" x="{W/2}" y="292" text-anchor="middle" style="animation-delay:{i*3.5}s">'
        f'<tspan fill="{MINT}">&gt; </tspan>{escape(r)}<tspan class="cur" fill="{CYAN}">_</tspan></text>'
        for i, r in enumerate(roles)
    )
    cycle = 3.5 * len(roles)

    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Idris Adedeji, software engineer">
  <title>Idris Adedeji (Heebu), software engineer</title>
  <defs>
    <radialGradient id="g1" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
    <radialGradient id="g2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{CYAN}" stop-opacity="0.45"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
    <linearGradient id="name" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
      <stop offset="0" stop-color="{CYAN}"/><stop offset="0.35" stop-color="{LILAC}"/><stop offset="0.7" stop-color="{MINT}"/><stop offset="1" stop-color="{CYAN}"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{W} 0" dur="9s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
    <mask id="floorMask"><rect x="0" y="{horizon}" width="{W}" height="{H-horizon}" fill="url(#fade)"/></mask>
    <clipPath id="floorClip"><rect x="0" y="{horizon}" width="{W}" height="{H-horizon}"/></clipPath>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
    <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0.10"/></linearGradient>
  </defs>
  <style>
    .p {{ animation: float ease-in-out infinite alternate; }}
    @keyframes float {{ 0% {{ transform: translateY(0); opacity: .15; }} 50% {{ opacity: .9; }} 100% {{ transform: translateY(-26px); opacity: .2; }} }}
    .floor {{ animation: run 1.1s linear infinite; }}
    @keyframes run {{ from {{ transform: translateY(0); }} to {{ transform: translateY(16px); }} }}
    .blob1 {{ animation: drift1 14s ease-in-out infinite alternate; }}
    .blob2 {{ animation: drift2 17s ease-in-out infinite alternate; }}
    @keyframes drift1 {{ to {{ transform: translate(160px, 40px) scale(1.15); }} }}
    @keyframes drift2 {{ to {{ transform: translate(-180px, -30px) scale(1.2); }} }}
    .role {{ font: 500 19px {MONO}; fill: {TEXT}; opacity: 0; animation: role {cycle}s infinite; }}
    @keyframes role {{ 0% {{ opacity: 0; transform: translateY(8px); }} 4% {{ opacity: 1; transform: translateY(0); }} 21% {{ opacity: 1; transform: translateY(0); }} 25% {{ opacity: 0; transform: translateY(-8px); }} 100% {{ opacity: 0; }} }}
    .cur {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .dot {{ animation: pulse 1.8s ease-out infinite; transform-origin: 1043px 40px; }}
    @keyframes pulse {{ 0% {{ transform: scale(1); opacity: .9; }} 100% {{ transform: scale(3.2); opacity: 0; }} }}
    .scan {{ animation: scan 7s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-120px); }} to {{ transform: translateY({H}px); }} }}
    .name {{ font: 800 84px {SANS}; letter-spacing: 6px; }}
    .hud {{ font: 600 12px {MONO}; letter-spacing: 3px; fill: {DIM}; }}
    .sub {{ font: 600 15px {MONO}; letter-spacing: 5px; fill: {MUTED}; }}
    {REDUCED}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <circle class="blob1" cx="300" cy="140" r="260" fill="url(#g1)"/>
    <circle class="blob2" cx="900" cy="250" r="280" fill="url(#g2)"/>

    <g mask="url(#floorMask)" stroke="{LILAC}" stroke-opacity="0.45" stroke-width="1">
      {''.join(verticals)}
      <g clip-path="url(#floorClip)"><g class="floor">{horizontals}</g></g>
    </g>
    <line x1="0" y1="{horizon}" x2="{W}" y2="{horizon}" stroke="{CYAN}" stroke-opacity="0.6"/>

    {''.join(particles)}
    <rect class="scan" x="0" y="0" width="{W}" height="120" fill="url(#scan)"/>

    <!-- HUD -->
    <text class="hud" x="40" y="44">HEEBU://PRIME  ·  v2026.12</text>
    <circle class="dot" cx="1043" cy="40" r="4" fill="{MINT}"/>
    <circle cx="1043" cy="40" r="4" fill="{MINT}"/>
    <text class="hud" x="1056" y="44" fill="{MINT}" style="fill:{MINT}">ONLINE</text>
    <path d="M24 70 V24 H70 M{W-70} 24 H{W-24} V70 M24 {H-70} V{H-24} H70 M{W-70} {H-24} H{W-24} V{H-70}" stroke="{CYAN}" stroke-opacity="0.7" stroke-width="2" fill="none"/>

    <!-- name -->
    <text class="name" x="{W/2}" y="178" text-anchor="middle" fill="url(#name)" filter="url(#blur)" opacity="0.55">IDRIS ADEDEJI</text>
    <text class="name" x="{W/2}" y="178" text-anchor="middle" fill="url(#name)">IDRIS ADEDEJI</text>
    <text class="sub" x="{W/2}" y="222" text-anchor="middle">SOFTWARE ENGINEER  ·  SYSTEMS BUILDER  ·  FRAMEWORK AUTHOR</text>

    {role_nodes}

    <text class="hud" x="40" y="{H-34}">LAGOS, NG  ·  UTC+1</text>
    <text class="hud" x="{W-40}" y="{H-34}" text-anchor="end">MOBILE · WEB · BACKEND · TOOLING</text>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{LINE}"/>
</svg>'''


# ---------------------------------------------------------------------- terminal
def terminal():
    W = 1000
    T = 18.0  # loop length
    CW = 9.65  # approx mono char width at 16px
    x0, y0, step = 36, 92, 30
    prompt_w = len("heebu@prime:~$ ") * CW

    script = [
        ("cmd", "whoami", 0.6),
        ("out", [(TEXT, "Idris Adedeji"), (DIM, "  ·  "), (MUTED, "software engineer"), (DIM, "  ·  "), (MUTED, "Lagos, NG")], 1.7),
        ("cmd", "cat ~/profile.yml", 2.4),
        ("out", [(LILAC, "role      "), (DIM, "→ "), (TEXT, "software engineer across mobile, web, backend & tooling")], 3.8),
        ("out", [(LILAC, "languages "), (DIM, "→ "), (TEXT, "Dart · TypeScript · JavaScript")], 4.1),
        ("out", [(LILAC, "stack     "), (DIM, "→ "), (TEXT, "Flutter · Dart Frog · React · Next.js · Node.js · Supabase · Firebase")], 4.4),
        ("out", [(LILAC, "building  "), (DIM, "→ "), (TEXT, "flart, a Flutter-style web framework in pure Dart")], 4.7),
        ("out", [(LILAC, "focus     "), (DIM, "→ "), (TEXT, "offline-first systems, dev tooling, full-stack Dart")], 5.0),
        ("cmd", "./status --now", 6.0),
        ("out", [(MINT, "● "), (MINT, "open to ambitious product & systems work")], 7.4),
        ("idle", None, 8.0),
    ]
    H = y0 + step * (len(script) - 1) + 44

    defs, body = [], []
    for i, (kind, payload, t) in enumerate(script):
        y = y0 + i * step
        show = f'<set attributeName="opacity" to="1" begin="loop.begin+{t}s" dur="{T - t:.2f}s"/>'
        prompt = (
            f'<tspan fill="{MINT}">heebu@prime</tspan><tspan fill="{DIM}">:</tspan>'
            f'<tspan fill="{LILAC}">~</tspan><tspan fill="{TEXT}">$ </tspan>'
        )
        if kind == "cmd":
            typed = 0.07 * len(payload) + 0.2
            w = len(payload) * CW + 4
            kt = typed / (T - t)
            defs.append(
                f'<clipPath id="c{i}"><rect x="{x0 + prompt_w:.1f}" y="{y-18}" width="0" height="26">'
                f'<animate attributeName="width" values="0;{w:.1f};{w:.1f}" keyTimes="0;{kt:.4f};1" '
                f'dur="{T - t:.2f}s" begin="loop.begin+{t}s"/></rect></clipPath>'
            )
            cx = x0 + prompt_w
            body.append(
                f'<g opacity="0">{show}<text x="{x0}" y="{y}" class="t">{prompt}</text>'
                f'<text x="{cx:.1f}" y="{y}" class="t" fill="{CYAN}" clip-path="url(#c{i})">{escape(payload)}</text>'
                f'<rect y="{y-15}" width="9" height="19" fill="{CYAN}" opacity="0.85" x="{cx:.1f}">'
                f'<animate attributeName="x" values="{cx:.1f};{cx + w:.1f}" dur="{typed:.2f}s" begin="loop.begin+{t}s" fill="freeze"/>'
                f'<set attributeName="opacity" to="0" begin="loop.begin+{t + typed + 0.5:.2f}s" dur="{T - t - typed - 0.5:.2f}s"/>'
                f'</rect></g>'
            )
        elif kind == "out":
            spans = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for c, s in payload)
            body.append(
                f'<g opacity="0">{show}<animateTransform attributeName="transform" type="translate" '
                f'values="-8 0;0 0" dur="0.25s" begin="loop.begin+{t}s" fill="freeze"/>'
                f'<text x="{x0 + 18}" y="{y}" class="t">{spans}</text></g>'
            )
        else:
            body.append(
                f'<g opacity="0">{show}<text x="{x0}" y="{y}" class="t">{prompt}</text>'
                f'<rect class="blink" x="{x0 + prompt_w:.1f}" y="{y-15}" width="9" height="19" fill="{CYAN}"/></g>'
            )

    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal introduction">
  <title>heebu@prime: whoami</title>
  <defs>
    <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".7"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".25"/><stop offset="1" stop-color="{MINT}" stop-opacity=".7"/></linearGradient>
    {''.join(defs)}
  </defs>
  <style>
    .t {{ font: 500 16px {MONO}; white-space: pre; }}
    .blink {{ animation: b 1s steps(1) infinite; }}
    @keyframes b {{ 50% {{ opacity: 0; }} }}
    {REDUCED}
  </style>
  <rect width="0" height="0"><animate id="loop" attributeName="x" from="0" to="0" dur="{T}s" begin="0s;loop.end"/></rect>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{PANEL}" stroke="url(#bd)" stroke-width="1.5"/>
  <path d="M1 15 a14 14 0 0 1 14 -14 H{W-15} a14 14 0 0 1 14 14 V44 H1 Z" fill="#0E1426"/>
  <line x1="1" y1="44" x2="{W-1}" y2="44" stroke="{LINE}"/>
  <circle cx="28" cy="23" r="6" fill="#FF5F57"/><circle cx="48" cy="23" r="6" fill="#FEBC2E"/><circle cx="68" cy="23" r="6" fill="#28C840"/>
  <text x="{W/2}" y="28" text-anchor="middle" style="font: 500 13px {MONO}; fill: {DIM}; letter-spacing: 1px">heebu@prime — zsh — 120×32</text>
  {''.join(body)}
</svg>'''


# --------------------------------------------------------------------- project cards
CARDS = [
    dict(file="card-flart.svg", kind="FRAMEWORK", title="flart", status="ACTIVE R&D", sc=MINT, accent=CYAN,
         lines=["A lightweight, Flutter-style web framework written in", "pure Dart: widgets, layout and routing for the browser."],
         tags=["Dart", "Web", "Framework", "★ 4"]),
    dict(file="card-readmore.svg", kind="FULL-STACK PLATFORM", title="ReadMore", status="IN PROGRESS", sc=AMBER, accent=LILAC,
         lines=["News aggregation ecosystem: a Flutter mobile app, a", "Flart-powered web client and a Dart Frog backend."],
         tags=["Flutter", "Flart", "Dart Frog", "API"]),
    dict(file="card-nearlink.svg", kind="NETWORKING", title="NearLinkChat", status="SHIPPED", sc=MINT, accent=MINT,
         lines=["Offline messaging and voice calls between devices on", "the same local network, with no internet at all."],
         tags=["Flutter", "P2P", "LAN", "Offline-first"]),
    dict(file="card-prime.svg", kind="MOBILE", title="prime_brower", status="SHIPPED", sc=MINT, accent=PINK,
         lines=["A lightweight, fast web browser for mobile phones,", "built for speed on modest hardware."],
         tags=["Flutter", "Mobile", "Browser"]),
    dict(file="card-undergrad.svg", kind="BACKEND · OPEN API", title="undergraduate-api", status="OPEN SOURCE", sc=CYAN, accent=AMBER,
         lines=["An open API for students and universities, giving", "developers a base to build campus tools on."],
         tags=["Dart", "REST", "API"]),
    dict(file="card-quik.svg", kind="TWO-SIDED PLATFORM", title="quik", status="SHIPPED", sc=MINT, accent=CYAN,
         lines=["Food ordering for customers plus a companion app", "where restaurants register and run their kitchens."],
         tags=["Flutter", "Marketplace", "2 apps"]),
]


def card(c, idx):
    W, H = 600, 240
    per = 2 * (W + H)
    tags, tx = [], 32
    for t in c["tags"]:
        tw = len(t) * 7.9 + 24
        tags.append(
            f'<rect x="{tx}" y="186" width="{tw:.0f}" height="26" rx="13" fill="{c["accent"]}" fill-opacity="0.10" stroke="{c["accent"]}" stroke-opacity="0.45"/>'
            f'<text x="{tx + tw/2:.0f}" y="203.5" text-anchor="middle" class="tag" fill="{c["accent"]}">{escape(t)}</text>'
        )
        tx += tw + 10
    sw = len(c["status"]) * 8 + 34
    desc = "".join(
        f'<text x="32" y="{128 + i*25}" class="desc">{escape(l)}</text>' for i, l in enumerate(c["lines"])
    )
    delay = idx * 0.6
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(c['title'])}">
  <title>{escape(c['title'])}: {escape(' '.join(c['lines']))}</title>
  <defs>
    <radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{c['accent']}" stop-opacity=".22"/><stop offset=".6" stop-color="{c['accent']}" stop-opacity="0"/></radialGradient>
  </defs>
  <style>
    .run {{ stroke-dasharray: 140 {per - 140}; animation: run 6s linear infinite; animation-delay: -{delay}s; }}
    @keyframes run {{ to {{ stroke-dashoffset: -{per}; }} }}
    .pulse {{ animation: p 1.6s ease-in-out infinite; }}
    @keyframes p {{ 50% {{ opacity: .25; }} }}
    .grid {{ animation: g 12s linear infinite; }}
    @keyframes g {{ to {{ transform: translateX(-40px); }} }}
    .kind {{ font: 700 12px {MONO}; letter-spacing: 3px; fill: {c['accent']}; }}
    .title {{ font: 800 32px {SANS}; fill: {TEXT}; }}
    .desc {{ font: 400 16px {SANS}; fill: {MUTED}; }}
    .tag {{ font: 600 12.5px {MONO}; }}
    .st {{ font: 700 11.5px {MONO}; letter-spacing: 1.5px; fill: {c['sc']}; }}
    {REDUCED}
  </style>
  <clipPath id="cl"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  <g clip-path="url(#cl)">
    <rect width="{W}" height="{H}" fill="{PANEL}"/>
    <g class="grid" stroke="{c['accent']}" stroke-opacity=".06">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 80, 40))}</g>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>
  </g>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.5"/>
  <rect class="run" x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{c['accent']}" stroke-width="2" stroke-linecap="round"/>
  <text x="32" y="46" class="kind">{escape(c['kind'])}</text>
  <text x="32" y="88" class="title">{escape(c['title'])}</text>
  <rect x="{W - 32 - sw}" y="28" width="{sw}" height="26" rx="13" fill="{c['sc']}" fill-opacity=".12"/>
  <circle class="pulse" cx="{W - 32 - sw + 15}" cy="41" r="4" fill="{c['sc']}"/>
  <text x="{W - 32 - sw + 26}" y="45.5" class="st">{escape(c['status'])}</text>
  {desc}
  {''.join(tags)}
  <text x="{W-32}" y="204" text-anchor="end" style="font: 600 13px {MONO}; fill: {DIM}">view repo →</text>
</svg>'''


# ------------------------------------------------------------------------ divider
def divider():
    W, H = 1200, 24
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{LILAC}" stop-opacity=".5"/><stop offset="1" stop-color="{MINT}" stop-opacity="0"/></linearGradient>
    <linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>.m {{ animation: m 4s cubic-bezier(.6,0,.4,1) infinite; }} @keyframes m {{ from {{ transform: translateX(-240px); }} to {{ transform: translateX({W}px); }} }} {REDUCED}</style>
  <rect x="0" y="11.5" width="{W}" height="1" fill="url(#l)"/>
  <rect class="m" x="0" y="10.5" width="240" height="3" rx="1.5" fill="url(#b)"/>
  <g fill="{LILAC}"><rect x="{W/2-26}" y="9" width="6" height="6" transform="rotate(45 {W/2-23} 12)"/><rect x="{W/2-3}" y="9" width="6" height="6" transform="rotate(45 {W/2} 12)" fill="{CYAN}"/><rect x="{W/2+20}" y="9" width="6" height="6" transform="rotate(45 {W/2+23} 12)"/></g>
</svg>'''


# ------------------------------------------------------------------- arcade header
def sprite(px, color, cls, x, y, s=6):
    rects = []
    for r, row in enumerate(px):
        for col, ch in enumerate(row):
            if ch == "#":
                rects.append(f'<rect x="{col*s}" y="{r*s}" width="{s}" height="{s}"/>')
    return f'<g transform="translate({x} {y})"><g class="{cls}" fill="{color}">{"".join(rects)}</g></g>'


INVADER_A = ["..#.....#..", "...#...#...", "..#######..", ".##.###.##.", "###########", "#.#######.#", "#.#.....#.#", "...##.##..."]
INVADER_B = ["..#.....#..", "#..#...#..#", "#.#######.#", "###.###.###", "###########", ".#########.", "..#.....#..", ".#.......#."]


def arcade():
    W, H = 1200, 150
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Player 1: Heebu. Press start.">
  <title>Contribution snake: player 1, Heebu</title>
  <style>
    .px {{ font: 700 15px {MONO}; letter-spacing: 3px; }}
    .big {{ font: 800 30px {MONO}; letter-spacing: 8px; }}
    .start {{ animation: s 1.1s steps(1) infinite; }}
    @keyframes s {{ 50% {{ opacity: 0; }} }}
    .fa {{ animation: fa 1.2s steps(1) infinite; }}
    .fb {{ animation: fb 1.2s steps(1) infinite; }}
    @keyframes fa {{ 50% {{ opacity: 0; }} }}
    @keyframes fb {{ 0% {{ opacity: 0; }} 50% {{ opacity: 1; }} }}
    .bob {{ animation: bob 2.4s ease-in-out infinite alternate; }}
    @keyframes bob {{ to {{ transform: translateX(40px); }} }}
    .bob2 {{ animation: bob2 2.4s ease-in-out infinite alternate; }}
    @keyframes bob2 {{ to {{ transform: translateX(-40px); }} }}
    .score {{ animation: sc 3s steps(6) infinite; }}
    {REDUCED}
  </style>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>
  <g stroke="{LILAC}" stroke-opacity=".05">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(4, H, 4))}</g>
  <text x="36" y="44" class="px" fill="{MINT}">1UP  HEEBU</text>
  <text x="36" y="70" class="px" fill="{TEXT}">LEVEL 2026</text>
  <text x="{W-36}" y="44" class="px" fill="{AMBER}" text-anchor="end">HI-SCORE</text>
  <text x="{W-36}" y="70" class="px" fill="{TEXT}" text-anchor="end">EVERY COMMIT</text>
  <text x="{W/2}" y="64" class="big" fill="{CYAN}" text-anchor="middle">CONTRIBUTION SNAKE</text>
  <text x="{W/2}" y="104" class="px start" fill="{PINK}" text-anchor="middle">▶ PRESS START ◀</text>
  <g class="bob">{sprite(INVADER_A, LILAC, "fa", 300, 96)}{sprite(INVADER_B, LILAC, "fb", 300, 96)}</g>
  <g class="bob2">{sprite(INVADER_A, MINT, "fb", 834, 96)}{sprite(INVADER_B, MINT, "fa", 834, 96)}</g>
  <text x="36" y="{H-22}" class="px" fill="{DIM}" style="font-size:12px">CREDITS ∞</text>
  <text x="{W-36}" y="{H-22}" class="px" fill="{DIM}" text-anchor="end" style="font-size:12px">GRID · LAST 12 MONTHS</text>
</svg>'''


# ------------------------------------------------------------------------- footer
def footer():
    W, H = 1200, 220

    def wave(amp, length, y):
        d = f"M0 {y}"
        x = 0
        while x < W * 2 + length:
            d += f" q {length/4} {-amp} {length/2} 0 t {length/2} 0"
            x += length
        return d + f" V {H} H 0 Z"

    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Let's build something that ships.">
  <title>Let's build something that ships.</title>
  <defs>
    <linearGradient id="w1" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
    <linearGradient id="w2" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}"/><stop offset="1" stop-color="{MINT}"/></linearGradient>
    <linearGradient id="tx" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
      <stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{LILAC}"/><stop offset="1" stop-color="{MINT}"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{W} 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  </defs>
  <style>
    .a {{ animation: a 9s linear infinite; }} .b {{ animation: a 13s linear infinite reverse; }} .c {{ animation: a 17s linear infinite; }}
    @keyframes a {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-400px); }} }}
    {REDUCED}
  </style>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <path class="c" d="{wave(18, 400, 150)}" fill="url(#w2)" opacity=".18"/>
    <path class="b" d="{wave(22, 400, 165)}" fill="url(#w1)" opacity=".28"/>
    <path class="a" d="{wave(14, 400, 182)}" fill="url(#w2)" opacity=".5"/>
    <text x="{W/2}" y="78" text-anchor="middle" style="font: 800 40px {SANS}" fill="url(#tx)">Let's build something that ships.</text>
    <text x="{W/2}" y="114" text-anchor="middle" style="font: 600 14px {MONO}; letter-spacing: 4px; fill: {MUTED}">HEEBU  ·  SOFTWARE ENGINEER  ·  LAGOS → EVERYWHERE</text>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{LINE}"/>
</svg>'''


if __name__ == "__main__":
    write("hero.svg", hero())
    write("terminal.svg", terminal())
    for i, c in enumerate(CARDS):
        write(c["file"], card(c, i))
    write("divider.svg", divider())
    write("arcade.svg", arcade())
    write("footer.svg", footer())
