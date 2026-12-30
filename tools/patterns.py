#!/usr/bin/env python3
"""Draws the patterns and pictures of the sections: Andalusian tiles, battlements and scenes around the fortress.

Usage: patterns.py     (writes into site/assets/img; site.css places them)
"""
import math
import re
from pathlib import Path

from desert import BLANKET, CLOTH, CREAM, DARK, camel, palm, walker
from letters_shapes import GATE, WALLS

IMG = Path(__file__).resolve().parent.parent / "site/assets/img"
DEEP, LIGHT, LINE = "#0f2e33", "#1c4a50", "#3f7a80"


def star(radius, x, y):
    """The khatam: two squares, one turned by an eighth."""
    dent = radius * math.cos(math.pi / 4) / math.cos(math.pi / 8)
    return "M" + "L".join(f"{x + r * math.cos(i * math.pi / 8):.1f} {y + r * math.sin(i * math.pi / 8):.1f}"
                          for i in range(16) for r in [radius if i % 2 == 0 else dent]) + "Z"


def save(name, width, height, body):
    (IMG / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{body}</svg>\n', "utf-8")


def sebka():
    """The net of curved lozenges on the Giralda in Seville, with a bud in each."""
    lines = "".join(f"M{x} 60C{x} 36 {x + s * 15} 42 {x + s * 17} 31S{x + s * 35} 24 {x + s * 35} 0"
                    f"M{x} 60C{x} 84 {x + s * 15} 78 {x + s * 17} 89S{x + s * 35} 96 {x + s * 35} 120" for x, s in ((0, 1), (70, -1)))
    bud = "M{0} {1}q9 12 0 24q-9 -12 0 -24M{0} {2}q-3 10 -12 11q3 -9 12 -11M{0} {2}q3 10 12 11q-3 -9 -12 -11"
    save("sebka", 70, 120, f'<path fill="none" stroke="#000" stroke-width="1.5" d="{lines}{bud.format(35, 46, 66)}'
         f'{bud.format(0, -14, 6)}{bud.format(70, -14, 6)}{bud.format(0, 106, 126)}{bud.format(70, 106, 126)}"/>')


def birds():
    """The Nasrid bird of the Alhambra: triangles whose sides bend out and in again."""
    side, high = 80, round(80 * math.sqrt(3), 2)
    lines = ""
    for row in range(-1, 4):
        for column in range(-1, 3):
            x, y = column * side + (row % 2) * side / 2, row * high / 2
            for angle in (0, 60, 120):
                dx, dy = side / 2 * math.cos(math.radians(angle)), side / 2 * math.sin(math.radians(angle))
                r = side / 3.4
                lines += f"M{x:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 0 1 {dx:.1f} {dy:.1f}a{r:.1f} {r:.1f} 0 0 0 {dx:.1f} {dy:.1f}"
    dots = "".join(star(6, x, y) for x, y in ((0, 0), (80, 0), (0, high), (80, high), (40, high / 2)))
    save("birds", side, high, f'<path fill="none" stroke="#000" stroke-width="1.5" d="{lines}{dots}"/>')


def battlements():
    save("battlements", 44, 26, '<path d="M0 26V24H4V16H9V9H14V2H30V9H35V16H40V24H44V26Z"/>')


def lobed(middle, low, width, height, lobes=7):
    """An arch of small arcs on two straight sides."""
    r = width / 2
    spring = low - (height - r)
    points = [(middle - r * math.cos(math.pi * i / lobes), spring - r * math.sin(math.pi * i / lobes)) for i in range(lobes + 1)]
    bow = r * math.sin(math.pi / lobes / 2) * 1.12
    arcs = "".join(f"A{bow:.1f} {bow:.1f} 0 0 1 {x:.1f} {y:.1f}" for x, y in points[1:])
    return f"M{middle - r:.1f} {low}V{spring:.1f}{arcs}V{low}Z"


def step():
    save("arch-step", 240, 150,
         f'<path fill="{LIGHT}" d="M8 150V20A12 12 0 0 1 20 8H220A12 12 0 0 1 232 20V150Z"/>'
         f'<path fill="none" stroke="{LINE}" stroke-width="1.5" d="M15 150V22A7 7 0 0 1 22 15H218A7 7 0 0 1 225 22V150Z{star(15, 40, 40)}{star(6, 40, 40)}{star(15, 200, 40)}{star(6, 200, 40)}"/>'
         f'<path fill="{DEEP}" stroke="{CLOTH}" stroke-width="2.5" d="{lobed(120, 151, 124, 122)}"/>'
         f'<path fill="{CLOTH}" d="M52 96h13v5h-3v50h-7v-50h-3zM175 96h13v5h-3v50h-7v-50h-3z"/>')


def framed(name, scene):
    """A picture in a wall, seen through a lobed arch."""
    arch = lobed(180, 372, 268, 334, 9)
    corners = "".join(star(20, x, 40) + star(8, x, 40) for x in (42, 318))
    save(name, 360, 380,
         f'<defs><clipPath id="a"><path d="{arch}"/></clipPath><linearGradient id="s" x2="0" y2="1"><stop stop-color="#f7a58a"/><stop offset=".75" stop-color="#ffd7a6"/></linearGradient>'
         f'<radialGradient id="g"><stop stop-color="#ffd48f" stop-opacity=".75"/><stop offset="1" stop-color="{CLOTH}" stop-opacity="0"/></radialGradient></defs>'
         f'<rect width="360" height="380" rx="24" fill="{LIGHT}"/><path fill="none" stroke="{LINE}" stroke-width="1.5" d="M10 380V30A20 20 0 0 1 30 10H330A20 20 0 0 1 350 30V380{corners}"/>'
         f'<g clip-path="url(#a)">{scene}</g><path fill="none" stroke="{CLOTH}" stroke-width="3" d="{arch}"/>')


def privacy():
    stars = "".join(star(r, x, y) for r, x, y in ((5, 92, 150), (4, 268, 138), (5, 120, 92), (4, 238, 88), (6, 180, 72), (4, 76, 210), (4, 285, 205)))
    framed("privacy", f'<path fill="{DEEP}" d="M0 0h360v380H0z"/><circle fill="url(#g)" cx="180" cy="228" r="150"/><path fill="{CREAM}" d="{stars}"/>'
           f'<g transform="translate(180 228) scale(1.080)"><path fill="{LIGHT}" stroke="{CLOTH}" stroke-width="2.200" stroke-linejoin="round" d="{WALLS}"/></g>'
           f'<rect x="136" y="158" width="88" height="142" rx="14" fill="#0b2226" stroke="{CLOTH}" stroke-width="2.500"/><rect x="143" y="166" width="74" height="126" rx="8" fill="{CREAM}"/>'
           f'<path fill="none" stroke="{DEEP}" stroke-width="7" d="M163 216V201a17 17 0 0 1 34 0V216"/><rect x="153" y="213" width="54" height="45" rx="9" fill="{DEEP}"/>'
           f'<path fill="{CLOTH}" d="{star(15, 180, 235)}"/><path fill="{DEEP}" d="M180 227a5 5 0 0 1 2.500 9.300l1.800 7.200h-8.600l1.800 -7.200a5 5 0 0 1 2.500 -9.300z"/>'
           f'<g fill="{CLOTH}"><circle cx="162" cy="275" r="3.500"/><circle cx="174" cy="275" r="3.500"/><circle cx="186" cy="275" r="3.500"/><circle cx="198" cy="275" r="3.500"/></g>')


def castle():
    """A castle on its hill, seen from the front. Its gate stands on 0 0."""
    def tower(x, top, w, colour, teeth):
        rim, n = 2.5, 2 * teeth - 1
        tooth = (w + 2 * rim) / n
        crown = "".join(f"M{x - rim + i * tooth:.1f} {top + 1}v-6h{tooth:.1f}v6z" for i in range(0, n, 2))
        return f'<path fill="{colour}" d="M{x} 24V{top + 5}H{x + w}V24zM{x - rim} {top}h{w + 2 * rim}v6h-{w + 2 * rim}z{crown}"/>'

    def flag(x, top):
        return f'<path stroke="{DARK}" stroke-width="1.6" d="M{x} {top}v-20"/><path fill="#a2482f" d="M{x} {top - 20}q7 -4 15 1q-6 2 -6 5q-5 -1 -9 2z"/>'
    back, front = "#6d3540", DARK
    lights = "".join(f'<path d="M{x} {y}v-5a2.5 3 0 0 1 5 0v5z"/>' for x, y in (
        (-2.5, -66), (-10.5, -50), (5.5, -50), (-49.5, -36), (44.5, -36), (-49.5, -18), (44.5, -18), (-28.5, -40), (23.5, -40)))
    return (flag(0, -90) + flag(-47, -56) + flag(47, -56) + tower(-17, -84, 34, back, 4) + tower(-33, -56, 14, back, 2) + tower(19, -56, 14, back, 2)
            + tower(-40, -26, 80, front, 9) + tower(-57, -50, 20, front, 3) + tower(37, -50, 20, front, 3) + tower(-13, -34, 26, front, 3)
            + f'<g fill="#ffd48f">{lights}<path d="M-7 4v-14a7 9 0 0 1 14 0v14z"/></g><path fill="none" stroke="{front}" stroke-width="1.2" d="M-2.500 4V-18M2.500 4V-18M-7 -8H7M-7 -2H7"/>')


def journey():
    fort = f'<g transform="translate(234 232) scale(1.08)">{castle()}</g>'
    framed("journey", f'<path fill="url(#s)" d="M0 0h360v380H0z"/><circle fill="{CREAM}" fill-opacity=".35" cx="124" cy="138" r="58"/><circle fill="{CREAM}" cx="124" cy="138" r="39"/>'
           f'{fort}<path fill="#e98d74" d="M0 246C70 226 130 238 180 234S300 232 360 240V380H0z"/><path fill="#d27a68" d="M0 262C90 226 170 268 240 262S330 236 360 240V380H0z"/>'
           f'<path fill="#ffd9b0" d="M120 380C150 340 240 336 226 306C216 290 184 288 214 266C226 256 230 248 227 235H241C245 250 238 260 232 270C226 284 262 290 262 312C262 342 214 346 214 380z"/><path fill="#b8655f" d="M0 330C60 300 120 330 150 380H0z"/>'
           + palm(76, 322, 92, -8, 38) + palm(100, 326, 66, 14, 30) + f'<g transform="translate(182 352) scale(1.450)">{walker("#0e6469")}</g>')


def gates():
    def way(x, inner):
        return (f'<g transform="translate({x} 0)"><path fill="{LIGHT}" d="M0 250V96C0 44 34 14 74 4C114 14 148 44 148 96V250Z"/><path fill="none" stroke="{CLOTH}" stroke-width="2" d="M5 250V97C5 48 37 20 74 10C111 20 143 48 143 97V250"/>'
                f'<clipPath id="w{x}"><path d="M18 250V99C18 58 44 34 74 25C104 34 130 58 130 99V250Z"/></clipPath><g clip-path="url(#w{x})">{inner}</g></g>')
    view = (f'<path fill="url(#s)" d="M0 0h148v250H0z"/><circle fill="{CREAM}" cx="74" cy="128" r="24"/><path fill="#e98d74" d="M0 178C40 154 90 176 148 160V250H0z"/><path fill="#b8655f" d="M0 206C50 184 90 214 148 200V250H0z"/>'
            f'<path fill="#25464b" d="M18 25L36 38V244L18 250zM130 25L112 38V244L130 250z"/>')
    leaf = '<path fill="none" stroke="#3b646a" stroke-width="2.500" d="M{0} 112c0-22 12-38 28-46v66H{0}zM{0} 148h28v88H{0}z"/>'
    doors = (f'<path fill="#25464b" d="M0 0h148v250H0z"/>{leaf.format(34)}<g transform="matrix(-1 0 0 1 148 0)">{leaf.format(34)}</g><path stroke="#0b2226" stroke-width="2" d="M74 0V250"/>'
             f'<path fill="{CLOTH}" d="M22 138h104v9H22z"/><path fill="{CLOTH}" stroke="#25464b" stroke-width="2" d="{star(20, 74, 142)}"/><path fill="#25464b" d="M74 136a4 4 0 0 1 2 7.500l1.500 7h-7l1.500 -7a4 4 0 0 1 2 -7.500z"/>')
    sky = '<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#f7a58a"/><stop offset=".75" stop-color="#ffd7a6"/></linearGradient></defs>'
    save("gate-open", 148, 250, sky + way(0, view))
    save("gate-locked", 148, 250, way(0, doors))


def phone(x, y, screen):
    return (f'<g transform="translate({x} {y})"><rect width="58" height="98" rx="9" fill="#0b2226" stroke="{CLOTH}" stroke-width="2"/><rect x="5" y="6" width="48" height="86" rx="5" fill="{CREAM}"/>'
            f'<g transform="translate(29 38) scale(.170)"><path fill="{DEEP}" d="{WALLS}"/><path fill="#ffd48f" d="{GATE}"/></g>{screen}</g>')


def market(name, stripes, goods):
    """A stall in the souk: an arch in the wall, an awning over it, and a counter."""
    arch = lobed(180, 201, 250, 178, 9)
    w, n = 28, 10
    awning = "".join(f'<path fill="{stripes[i % 2]}" d="M{52 + i * 25.6:.1f} 34H{52 + (i + 1) * 25.6:.1f}L{40 + (i + 1) * w} 74a14 11 0 0 1 -28 0z"/>' for i in range(n))
    save(name, 360, 220,
         f'<defs><radialGradient id="g"><stop stop-color="#ffd48f" stop-opacity=".6"/><stop offset="1" stop-color="{CLOTH}" stop-opacity="0"/></radialGradient></defs>'
         f'<path fill="{LIGHT}" d="M0 0h360v220H0z"/><path fill="none" stroke="{LINE}" stroke-width="1.5" d="{star(17, 24, 110)}{star(7, 24, 110)}{star(17, 336, 110)}{star(7, 336, 110)}{star(17, 24, 156)}{star(7, 24, 156)}{star(17, 336, 156)}{star(7, 336, 156)}"/>'
         f'<path fill="{DEEP}" stroke="{CLOTH}" stroke-width="2" d="{arch}"/><ellipse fill="url(#g)" cx="180" cy="135" rx="118" ry="84"/>'
         f'{goods}<path fill="{DARK}" d="M36 184h288v36H36z"/><path fill="{CLOTH}" d="M30 178h300v8H30z"/><path fill="none" stroke="#8a5a5a" stroke-width="1.5" d="{"".join(star(9, x, 203) for x in range(60, 320, 30))}"/>'
         f'{awning}<path fill="{DARK}" d="M48 28h264v7H48z"/>')


def stalls():
    line = f'<path stroke="{DEEP}" stroke-opacity=".3" stroke-width="4" stroke-linecap="round" d="M17 68H41M21 77H37"/>'
    bag = lambda x, colour: (f'<path fill="none" stroke="{CREAM}" stroke-width="2.5" d="M{x + 12} 142v-7a9 9 0 0 1 18 0v7"/><path fill="{colour}" d="M{x} 141h42l4 37h-50z"/><path fill="{CREAM}" d="{star(9, x + 21, 160)}"/>')
    jar = lambda x, colour: f'<path fill="{colour}" d="M{x} 178c-13 -9 -13 -25 -3 -31v-7h-3v-4h20v4h-3v7c10 6 10 22 -3 31z"/><path fill="none" stroke="{CREAM}" stroke-width="1.5" d="M{x - 8} 158h24M{x - 7} 163h22"/>'
    market("stall-huawei", ("#c4583f", CREAM), bag(82, "#c4583f") + phone(151, 80, line) + jar(240, "#0e6469") + jar(268, "#a2482f"))
    market("stall-play", ("#0e7a80", CREAM), jar(88, "#a2482f") + jar(116, "#0e6469") + phone(151, 80, line) + bag(228, "#0e7a80"))
    crate = (f'<g transform="translate(-2 -72)"><path fill="#a2482f" stroke="{DARK}" stroke-width="1.500" d="M-16 -22h32v27h-32z"/><path fill="none" stroke="{CREAM}" stroke-width="1.800" d="M0 -22V-6M-6 -11L0 -5L6 -11M-7 0H7"/></g>')
    save("caravan", 360, 220, f'<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#f7a58a"/><stop offset=".75" stop-color="#ffd7a6"/></linearGradient></defs><path fill="url(#s)" d="M0 0h360v220H0z"/>'
         f'<circle fill="{CREAM}" fill-opacity=".35" cx="262" cy="72" r="48"/><circle fill="{CREAM}" cx="262" cy="72" r="32"/><path fill="#e98d74" d="M0 150C70 116 150 160 230 144S330 128 360 134V220H0z"/>'
         + palm(318, 182, 84, -8, 34) + palm(340, 186, 60, 6, 26) + f'<path fill="#d27a68" d="M0 182C90 160 200 192 360 172V220H0z"/><path fill="#b8655f" d="M0 206C120 190 240 214 360 200V220H0z"/>'
         f'<g transform="translate(118 194) scale(1.250)">{camel(BLANKET + crate)}</g><g transform="translate(222 194) scale(1.250)">{walker("#0e6469")}</g>')


def signs():
    """The logo of each shop on a star that hangs from its stall. The logos in tools/logos stay as their owners drew them."""
    for name, width, height, size in (("google-play", 28.99, 31.99, 47), ("appgallery", 36, 36, 45), ("github", 98, 96, 50)):
        logo = (Path(__file__).parent / f"logos/{name}.svg").read_text("utf-8")
        logo = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", logo, flags=re.S)
        if name == "github":
            # GitHub has two marks, a white one and this black one for light grounds.
            logo = logo.replace('"white"', '"black"', 1)
        k = size / height
        x, y = 60 + (3 if name == "google-play" else 0) - width * k / 2, 82 - size / 2
        links = "".join(f'<ellipse cx="{c}" cy="{4 + 8 * i}" rx="{2.6 if i % 2 else 1.2}" ry="4.6"/>' for c in (39, 81) for i in range(5))
        save(f"sign-{name}", 120, 140,
             f'<defs><radialGradient id="g"><stop offset=".55" stop-color="#ffd48f" stop-opacity=".55"/><stop offset="1" stop-color="{CLOTH}" stop-opacity="0"/></radialGradient></defs>'
             f'<circle fill="url(#g)" cx="60" cy="82" r="58"/><g fill="none" stroke="{CLOTH}" stroke-width="1.5">{links}</g>'
             f'<path fill="{CLOTH}" d="{star(53, 60, 82)}"/><path fill="{DARK}" d="{star(49.5, 60, 82)}"/><path fill="{CREAM}" d="{star(47, 60, 82)}"/>'
             f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.4f})">{logo}</g>')


def lanterns():
    def lamp(x, drop, k):
        return (f'<path stroke="{CLOTH}" stroke-width="1.500" d="M{x} 0V{drop}"/><circle fill="url(#g)" cx="{x}" cy="{drop + 46 * k:.0f}" r="{84 * k:.0f}"/><g transform="translate({x} {drop}) scale({k})">'
                f'<path fill="{CLOTH}" d="M0 0L5 8Q20 14 24 26H-24Q-20 14 -5 8ZM-20 70H20L12 80H-12ZM0 80L4 90L0 98L-4 90Z"/><path fill="#ffd48f" stroke="{CLOTH}" stroke-width="2.500" d="M-24 26H24L30 48L20 70H-20L-30 48Z"/>'
                f'<path fill="none" stroke="{CLOTH}" stroke-width="2" d="M-24 26L-10 48L-20 70M24 26L10 48L20 70"/><path fill="{CREAM}" d="{star(10, 0, 48)}"/></g>')
    save("lanterns", 420, 300, f'<defs><radialGradient id="g"><stop stop-color="#ffd48f" stop-opacity=".5"/><stop offset="1" stop-color="{CLOTH}" stop-opacity="0"/></radialGradient></defs>'
         + lamp(80, 60, .85) + lamp(205, 120, 1.2) + lamp(330, 36, .95))


def skyline():
    """Towers, a dome and cypresses, as the Alhambra stands above Granada."""
    def tower(x, top, w):
        n = max(3, round(w / 16)) * 2 - 1
        teeth = "".join(f"M{x + i * w / n:.1f} {top + 1}v-9h{w / n:.1f}v9z" for i in range(0, n, 2))
        return f"M{x} 300V{top}h{w}V300z{teeth}"
    towers = "".join(tower(*t) for t in ((90, 170, 80), (170, 215, 170), (340, 130, 96), (436, 200, 150), (690, 205, 190), (880, 110, 110), (990, 190, 210), (1200, 150, 84), (1284, 214, 190)))
    dome = "M586 300V190h104V300zM592 190c0-34 24-46 46-62c22 16 46 28 46 62zM636 130v-22h4v22z"
    trees = "".join(f"M{x} 300C{x - 13} 270 {x - 11} {y + 40} {x} {y}C{x + 11} {y + 40} {x + 13} 270 {x} 300z" for x, y in ((60, 170), (30, 200), (320, 178), (560, 150), (540, 185), (870, 165), (1180, 175), (1490, 160), (1520, 190), (1560, 205)))
    holes = "".join(f'<path d="M{x} {y + 24}v-14a7 8 0 0 1 14 0v14z"/>' for x, y in ((123, 192), (368, 156), (396, 156), (632, 212), (905, 138), (928, 138), (951, 138), (1235, 176), (230, 238), (270, 238), (490, 224), (530, 224), (750, 230), (790, 230), (830, 230), (1050, 216), (1090, 216), (1130, 216), (1340, 236), (1390, 236), (1440, 236)))
    save("skyline", 1600, 300, f'<path fill="#16393f" d="M0 300V262Q400 236 800 256T1600 250V300z{towers}{dome}{trees}"/><g fill="#8a6a55">{holes}</g>')


if __name__ == "__main__":
    for draw in (sebka, birds, battlements, step, privacy, journey, gates, stalls, signs, lanterns, skyline):
        draw()
