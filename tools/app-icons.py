#!/usr/bin/env python3
"""Draws the icons of the Line apps (airootfs/usr/share/icons/hicolor/scalable/apps/line-*.svg).

  tools/app-icons.py [OUTPUT DIR]

One family, every app its own picture and colour: a rounded 112x112 tile like the
Line account icon. Change a drawing here and run it again.
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "airootfs/usr/share/icons/hicolor/scalable/apps")
W, K = "#ffffff", "#10161a"


def stroke(d, w=7, c=W, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def rect(x, y, w, h, r=0, f=W, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"{extra}/>'


def circ(x, y, r, f=W):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'


def path(d, f=W):
    return f'<path d="{d}" fill="{f}"/>'


def gear(cx, cy, ro, ri, teeth, f):
    import math
    pts, n = [], teeth * 4
    for i in range(n):
        a = 2 * math.pi * (i + .5) / n - math.pi / 2
        r = ro if i % 4 in (0, 1) else ri
        pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    return f'<path d="M{" L".join(pts)}Z" fill="{f}" stroke="{f}" stroke-width="5" stroke-linejoin="round"/>'


# name: (top colour, bottom colour, drawing)
ICONS = {
    "files": ("#4aa8ff", "#1f6fe0",
        path("M28 44a7 7 0 0 1 7-7h19l9 9h30a7 7 0 0 1 7 7v6H28z", "#cfe5ff") + rect(28, 52, 72, 42, 7)
        + rect(39, 78, 24, 6, 3, "#1f6fe0")),
    "terminal": ("#2d363c", "#12181c",
        stroke("M34 46l18 18-18 18", 9, "#5ee07a") + stroke("M62 84h32", 9)),
    "editor": ("#8b7bff", "#5a3fe0",
        rect(32, 28, 52, 72, 7) + rect(42, 44, 32, 5, 2.5, "#b9acff") + rect(42, 57, 32, 5, 2.5, "#b9acff") + rect(42, 70, 18, 5, 2.5, "#b9acff")
        + '<g transform="rotate(45 82 76)">' + rect(75, 44, 14, 46, 3, "#ffc83d") + rect(75, 44, 14, 9, 3, "#ff7a6b")
        + path("M75 90h14l-7 13z", K) + "</g>"),
    "notepad": ("#ffd84a", "#f5b400",
        rect(34, 34, 60, 66, 7) + "".join(rect(x, 26, 6, 16, 3, "#7a5900") for x in (44, 61, 78))
        + rect(44, 56, 40, 5, 2.5, "#e0a800") + rect(44, 69, 40, 5, 2.5, "#e0a800") + rect(44, 82, 24, 5, 2.5, "#e0a800")),
    "photos": ("#ff8fb8", "#e2447f",
        rect(26, 34, 76, 60, 8) + circ(46, 53, 8, "#ffc83d") + path("M32 88l22-24 13 13 11-11 18 22z", "#e2447f")),
    "reader": ("#ff6f61", "#cf2f2b",
        path("M64 42c-9-8-22-10-36-9v54c14-1 27 1 36 9z") + path("M64 42c9-8 22-10 36-9v54c-14-1-27 1-36 9z", "#ffd9d5")
        + stroke("M37 47c6 0 12 1 18 4M37 60c6 0 12 1 18 4", 4.5, "#e58a84") + stroke("M91 47c-6 0-12 1-18 4M91 60c-6 0-12 1-18 4", 4.5, "#d9635c")),
    "archive": ("#e0a15a", "#a9682a",
        rect(26, 32, 76, 22, 6) + rect(31, 54, 66, 42, 6, "#ffe9cf") + rect(58, 32, 12, 34, 0, "#a9682a")
        + rect(54, 62, 20, 18, 4, "#6f4217") + rect(60, 70, 8, 5, 2.5, "#ffe9cf")),
    "screenshot": ("#36c6d3", "#0f8794",
        stroke("M30 46V36a6 6 0 0 1 6-6h10M82 30h10a6 6 0 0 1 6 6v10M98 82v10a6 6 0 0 1-6 6H82M46 98H36a6 6 0 0 1-6-6V82", 8)
        + rect(42, 48, 44, 32, 7) + rect(54, 42, 20, 10, 4) + circ(64, 64, 10, "#0f8794") + circ(64, 64, 4.5)),
    "calculator": ("#ff9d3c", "#e06a0a",
        rect(34, 26, 60, 76, 9) + rect(42, 34, 44, 16, 4, "#e06a0a")
        + "".join(rect(x, y, 11, 10, 3, "#ffc592") for y in (57, 71, 85) for x in (42, 58.5)) + rect(75, 57, 11, 10, 3, "#e06a0a") + rect(75, 71, 11, 24, 3, "#e06a0a")),
    "player": ("#ff5f7e", "#b51f6b",
        circ(64, 64, 37) + path("M54 46.5c0-2.600 2.800-4.200 5-2.900l27 17.300c2 1.300 2 4.300 0 5.600L59 84.400c-2.200 1.400-5-.2-5-2.900z", "#d32f70")),
    "monitor": ("#1fb57a", "#0b7a4f",
        rect(24, 32, 80, 64, 9, "#063a27") + stroke("M32 66h14l8-20 13 38 9-18h20", 6.5, "#7cf2b0")),
    "sysinfo": ("#6c8cff", "#3550c8",
        rect(38, 38, 52, 52, 8) + "".join(rect(x, 26, 6, 12, 3, "#c5d0ff") + rect(x, 90, 6, 12, 3, "#c5d0ff") + rect(26, x, 12, 6, 3, "#c5d0ff") + rect(90, x, 12, 6, 3, "#c5d0ff") for x in (46, 61, 76))
        + circ(64, 51, 4.5, "#3550c8") + rect(60, 60, 8, 20, 4, "#3550c8")),
    "disks": ("#8fa0ad", "#51626f",
        rect(26, 30, 76, 30, 8) + rect(26, 68, 76, 30, 8, "#dbe3e9") + circ(88, 45, 5, "#39c653") + circ(88, 83, 5, "#ffb020")
        + rect(36, 42, 30, 6, 3, "#8fa0ad") + rect(36, 80, 30, 6, 3, "#8fa0ad")),
    "menu-editor": ("#5fd0a8", "#1d8f74",
        "".join(rect(x, y, 19, 19, 5, W if (x, y) != (79, 80) else "#0d5a48") for x in (30, 54.5, 79) for y in (30, 55, 80))),
    "emoji": ("#ffe066", "#ffb703",
        circ(64, 64, 37, "#fff3bf") + circ(51, 56, 5.5, K) + circ(77, 56, 5.5, K) + path("M44 69h40c0 12-9 20-20 20s-20-8-20-20z", "#c2410c")),
    "settings": ("#a4b0b8", "#5c6a74", gear(64, 64, 37, 28, 8, W) + circ(64, 64, 12.5, "#66747e")),
    "settings-advanced": ("#55636d", "#27323a",
        "".join(rect(28, y - 3, 72, 6, 3, "#9fb0bb") for y in (42, 64, 86)) + circ(48, 42, 10, "#5ee07a") + circ(80, 64, 10, "#4aa8ff") + circ(56, 86, 10, "#ffc83d")),
    "mirrors": ("#3cc0f0", "#1479b8",
        circ(64, 64, 36) + '<g fill="none" stroke="#1479b8" stroke-width="5"><ellipse cx="64" cy="64" rx="15" ry="36"/><path d="M29 64h70M34 45h60M34 83h60"/></g>'),
    "update": ("#4fd66a", "#1e7d32",
        stroke("M92 52a31 31 0 0 0-56-3M36 76a31 31 0 0 0 56 3", 9) + path("M98 33v24H74z") + path("M30 95V71h24z")),
    "logs": ("#c3a6ff", "#7c4dce",
        rect(34, 26, 60, 76, 8) + "".join(circ(45, y, 3.5, c) + rect(53, y - 2.5, w, 5, 2.5, "#cdbcf0") for y, w, c in ((43, 30, "#39c653"), (57, 24, "#ffb020"), (71, 30, "#e5484d"), (85, 18, "#39c653")))),
    "welcome": ("#7be08c", "#23a094",
        path("M64 30l34 29a5 5 0 0 1-3 9h-4v25a6 6 0 0 1-6 6H43a6 6 0 0 1-6-6V68h-4a5 5 0 0 1-3-9z")
        + path("M64 90S48 80.500 48 69.500c0-5 3.700-8.500 8.200-8.500 3.200 0 6.100 1.700 7.800 4.600 1.700-2.900 4.600-4.600 7.800-4.600 4.500 0 8.200 3.500 8.200 8.500C80 80.500 64 90 64 90z", "#23a094")),
    "boot-animation": ("#3a2f6b", "#17123a",
        "".join(circ(x, y, r, f) for x, y, r, f in ((64, 32, 7, W), (87, 41, 6.5, "#d9d2ff"), (96, 64, 6, "#b7abf7"), (87, 87, 5.500, "#9486ea"), (64, 96, 5, "#7264cf"), (41, 87, 4.500, "#5a4db0"), (32, 64, 4, "#4a3f95"), (41, 41, 3.500, "#40367f")))
        + path("M56 52l20 12-20 12z", "#5ee07a")),
    "education": ("#2f9e6e", "#0f5e4a",
        path("M64 34l44 19-44 19-44-19z") + path("M40 67v15c0 6 11 12 24 12s24-6 24-12V67l-24 10z", "#c9f2df") + stroke("M100 57v22", 5, "#ffc83d") + circ(100, 83, 5.5, "#ffc83d")),
    "install": ("#39c653", "#14692a",
        rect(59, 28, 10, 34, 5) + path("M42 53h44L64 78z") + stroke("M32 76v12a8 8 0 0 0 8 8h48a8 8 0 0 0 8-8V76", 9)),
    "app-finder": ("#f7a6ff", "#a83cc4",
        f'<circle cx="57" cy="57" r="23" fill="none" stroke="{W}" stroke-width="9"/>' + stroke("M75 75l20 20", 11)),
    "browser": ("#4aa8ff", "#1f6fe0",
        circ(64, 64, 36) + stroke("M28 64h72M64 28c10 10 10 62 0 72M64 28c-10 10-10 62 0 72", 4.5)
        + circ(64, 64, 36, "none") + f'<circle cx="64" cy="64" r="36" fill="none" stroke="{W}" stroke-width="5"/>'),
    "office-document": ("#4a7bff", "#1f4bc8",
        rect(34, 26, 60, 76, 7) + rect(44, 44, 40, 5, 2.5, "#c5d2ff") + rect(44, 57, 40, 5, 2.5, "#c5d2ff")
        + rect(44, 70, 40, 5, 2.5, "#c5d2ff") + rect(44, 83, 24, 5, 2.5, "#c5d2ff")),
    "office-spreadsheet": ("#1fb57a", "#0b7a4f",
        rect(28, 32, 72, 64, 7) + "".join(rect(28, y, 72, 2, 0, "#0b7a4f") for y in (48, 60, 72, 84))
        + "".join(rect(x, 32, 2, 64, 0, "#0b7a4f") for x in (52, 76))),
    "office-presentation": ("#ff8a3c", "#c44a0a",
        rect(22, 34, 84, 56, 6) + rect(60, 90, 8, 10, 0, "#c44a0a") + rect(40, 100, 48, 4, 2, "#c44a0a")
        + stroke("M34 76l12-14 12 10 10-20 20 16", 4.5, W)),
    "music": ("#e24aff", "#8b1fc8",
        circ(50, 88, 11) + circ(84, 82, 11) + rect(57, 34, 6, 54, 3) + rect(91, 28, 6, 54, 3)
        + path("M57 34l40-6v16l-40 6z")),
    "video": ("#ff5f3c", "#c4290a",
        circ(64, 64, 37) + path("M54 46.5c0-2.6 2.8-4.2 5-2.9l27 17.3c2 1.3 2 4.3 0 5.6L59 84.4c-2.2 1.4-5-.2-5-2.9z", W)),
    "chat": ("#5fd0a8", "#1d8f74",
        path("M28 50a16 16 0 0 1 16-16h40a16 16 0 0 1 16 16v20a16 16 0 0 1-16 16H60l-18 14V86h-2a16 16 0 0 1-16-16V50z")
        + "".join(circ(x, 60, 4.5, "#1d8f74") for x in (50, 64, 78))),
    "mail": ("#ffb020", "#c47a00",
        rect(24, 38, 80, 52, 6) + path("M24 44l40 28 40-28v-6H24z", "#fff3bf")
        + stroke("M24 44l40 28 40-28", 3, "#c47a00")),
    "install-app": ("#39c653", "#14692a",
        rect(40, 36, 48, 48, 8) + circ(64, 30, 6, W) + rect(61, 36, 6, 10, 0, "#14692a")
        + stroke("M48 68l12 10 20-24", 7, "#14692a")),
}

# Line family tile: dark graphite plate with a thin Line-green bottom accent
# bar instead of the old per-app bright colours. Keeps every drawing above
# unchanged (they are repainted in the family theme at render time).
TILE_TOP, TILE_BOT = "#1f2225", "#0d0f11"
ACCENT = "#39c653"

def recolour(art):
    """Repaint every per-app colour in the drawing to the family palette.
    Dark grays for the plate, white for the main icon shape, Line-green
    for any already-green detail (so the chat dots stay the brand green,
    the install checkmark stays green, etc.); every other colour collapses
    to a single neutral gray."""
    import re
    def repl(m):
        hx = m.group(0).lower()
        try:
            r, g, b = int(hx[1:3],16), int(hx[3:5],16), int(hx[5:7],16)
        except ValueError:
            return hx
        if r + g + b > 700: return "#e7e9ec"                    # near-white → bright
        if r + g + b < 120: return "#1a1c1f"                    # near-black → dark
        # Any noticeably green colour → Line accent green
        if g > r + 12 and g > b + 12: return ACCENT
        # Everything else → mid gray (keeps the dark + green discipline)
        return "#8a8d94"
    return re.sub(r'#[0-9a-fA-F]{6}', repl, art)

os.makedirs(OUT, exist_ok=True)
for name, (_top, _bottom, art) in ICONS.items():
    art = recolour(art)
    g = (f'<linearGradient id="t" x1="0" y1="0" x2="0" y2="1">'
         f'<stop stop-color="{TILE_TOP}"/><stop offset="1" stop-color="{TILE_BOT}"/></linearGradient>')
    # Thin Line-green bar across the bottom of the tile ties the family together
    accent_bar = f'<rect x="28" y="106" width="72" height="4" rx="2" fill="{ACCENT}" opacity="0.9"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">\n'
           f'<!-- Line Inc. (https://lineinc.ro), made by tools/app-icons.py -->\n'
           f'<defs>{g}</defs>\n<rect x="8" y="8" width="112" height="112" rx="26" fill="url(#t)"/>\n'
           f'{art}\n{accent_bar}\n</svg>\n')
    with open(os.path.join(OUT, f"line-{name}.svg"), "w") as f:
        f.write(svg)
print(len(ICONS), "icons in", os.path.relpath(OUT))
