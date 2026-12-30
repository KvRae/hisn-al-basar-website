#!/usr/bin/env python3
"""Draws the way of the part "How it works": the road, the star at each stop, and four gates that show what happens to a picture on the phone.

Usage: route.py     (writes into site/assets/img; site.css places them, motion.css lets the road grow)

What moves by itself inside a picture stands still for people who asked for less motion, in the state that explains the step.
"""
from patterns import DEEP, IMG, LIGHT, LINE, lobed, save, star

CREAM, DAWN, GOLD, GREY = "#fff3dc", "#ffb48f", "#ffd48f", "#a9c0c3"
W, H, X = 360, 300, 180
# The screen of the phone, and the picture on it that matters.
LEFT, TOP, WIDE, HIGH = 128, 84, 104, 196
PIC = (138, 142, 84, 72)
STYLE = """<style>@media (prefers-reduced-motion:no-preference){.scan{animation:s 4s ease-in-out infinite}.gl{animation:g 3s ease-in-out infinite alternate}
.f1,.f2,.f3{animation:f 4.5s ease-in-out infinite}.f2{animation-delay:.35s}.f3{animation-name:k;animation-delay:.7s}.lens{animation:l 6s ease-in-out infinite}
.dl,.dr{animation:a 6s cubic-bezier(.6,0,.2,1) infinite}.dr{animation-name:b}.seal{transform-box:fill-box;transform-origin:50% 50%;animation:z 6s ease-in-out infinite}}
@keyframes s{0%,100%{transform:translateY(-58px)}50%{transform:translateY(96px)}}@keyframes g{from{opacity:.6}to{opacity:1}}
@keyframes f{0%,10%{opacity:0}25%,55%{opacity:1}70%,100%{opacity:.15}}@keyframes k{0%,10%{opacity:0}25%,100%{opacity:1}}
@keyframes l{0%,100%{transform:translate(-14px,-10px)}30%{transform:translate(12px,-6px)}60%{transform:translate(4px,12px)}}
@keyframes a{0%,12%{transform:translateX(-52px)}40%,90%{transform:none}100%{transform:translateX(-52px)}}@keyframes b{0%,12%{transform:translateX(52px)}40%,90%{transform:none}100%{transform:translateX(52px)}}
@keyframes z{0%,38%{opacity:0;transform:scale(.3)}50%,88%{opacity:1;transform:none}96%,100%{opacity:0;transform:scale(.3)}}</style>"""
DEFS = (f'<defs><clipPath id="a"><path d="{lobed(X, 300, 268, 276, 9)}"/></clipPath><clipPath id="s"><rect x="{LEFT}" y="{TOP}" width="{WIDE}" height="{HIGH}" rx="9"/></clipPath>'
        '<radialGradient id="g"><stop stop-color="#ffd48f" stop-opacity=".55"/><stop offset="1" stop-color="#ffd48f" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="b" x2="0" y2="1"><stop stop-color="#ffd48f" stop-opacity="0"/><stop offset="1" stop-color="#ffd48f" stop-opacity=".7"/></linearGradient>'
        '<linearGradient id="d" x2="0" y2="1"><stop stop-color="#f7a58a"/><stop offset="1" stop-color="#ffe0b4"/></linearGradient></defs>')


def picture(x, y, width, height, veiled=True):
    """Never more than coloured tiles: the page is for everybody. Or a harmless sunset."""
    if not veiled:
        return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="4" fill="url(#d)"/><circle cx="{x + width * .68}" cy="{y + height * .42}" r="{height * .16:.1f}" fill="{CREAM}"/>'
                f'<path fill="#6d3540" d="M{x} {y + height}v{-height * .3:.1f}q{width * .3:.1f} {-height * .25:.1f} {width * .55:.1f} 0t{width * .45:.1f} 0v{height * .3:.1f}z"/>')
    colours, side = ("#c9785f", "#e39a7c", "#a34450", "#f0b795", "#7a3b4a"), 12
    return "".join(f'<rect x="{x + i * side}" y="{y + j * side}" width="{side + .3}" height="{side + .3}" fill="{colours[(i * 3 + j * 2 + i * j) % 5]}"/>'
                   for i in range(width // side) for j in range(height // side))


def phone(on_top=""):
    line = f'M150 98h34M150 106h22M138 122h70M138 130h48M138 224h60M138 232h40'
    page = (f'<rect x="{LEFT}" y="{TOP}" width="{WIDE}" height="{HIGH}" fill="#f4f8f8"/><circle cx="142" cy="102" r="5" fill="{GREY}"/>'
            f'<path stroke="{GREY}" stroke-width="3.500" stroke-linecap="round" d="{line}"/>{picture(*PIC)}{picture(138, 244, 84, 48, False)}')
    return (f'<rect x="{LEFT - 7}" y="{TOP - 9}" width="{WIDE + 14}" height="{HIGH + 50}" rx="16" fill="#071a1e" stroke="{LINE}" stroke-width="2"/>'
            f'<g clip-path="url(#s)">{page}{on_top}</g>')


def frame(x, y, width, height, name):
    """Corners around a part of the screen."""
    c = 11
    return (f'<path class="{name}" fill="none" stroke="{DEEP}" stroke-width="3.500" stroke-linecap="round" d="M{x} {y + c}V{y}H{x + c}M{x + width - c} {y}H{x + width}V{y + c}'
            f'M{x + width} {y + height - c}V{y + height}H{x + width - c}M{x + c} {y + height}H{x}V{y + height - c}"/>')


def gate(name, scene):
    corners = "".join(star(17, x, 34) + star(7, x, 34) for x in (38, W - 38))
    save(f"route-{name}", W, H, STYLE + DEFS +
         f'<path fill="{LIGHT}" d="M0 {H}V24A24 24 0 0 1 24 0H{W - 24}A24 24 0 0 1 {W} 24V{H}Z"/>'
         f'<path fill="none" stroke="{LINE}" stroke-width="1.5" d="M9 {H}V27A18 18 0 0 1 27 9H{W - 27}A18 18 0 0 1 {W - 9} 27V{H}{corners}"/>'
         f'<path fill="{DEEP}" stroke="{DAWN}" stroke-width="3" d="{lobed(X, 301, 268, 276, 9)}"/><g clip-path="url(#a)"><circle class="gl" cx="{X}" cy="180" r="150" fill="url(#g)"/>{scene}</g>')


def look():
    """Light falls on the whole screen, from the star of Hisn above it."""
    gate("look", phone(f'<g class="scan"><rect x="{LEFT}" y="110" width="{WIDE}" height="46" fill="url(#b)"/><path stroke="{DAWN}" stroke-width="3" d="M{LEFT} 156h{WIDE}"/></g>')
         + f'<path class="gl" fill="{GOLD}" d="{star(15, X, 52)}"/><path fill="{DEEP}" d="{star(6, X, 52)}"/>')


def pick():
    """Three parts are considered, and one stays marked."""
    gate("pick", phone(frame(134, 90, 92, 46, "f1")
                       + frame(134, 240, 92, 54, "f2")) + frame(PIC[0] - 7, PIC[1] - 7, PIC[2] + 14, PIC[3] + 14, "f3").replace(DEEP, GOLD).replace("3.500", "6"))


def sure():
    """A glass over the marked part, with bigger tiles in it."""
    x, y, r = 188, 178, 38
    tiles = "".join(f'<rect x="{x - 44 + i * 22}" y="{y - 44 + j * 22}" width="22.500" height="22.500" fill="{("#e39a7c", "#a34450", "#f0b795", "#c9785f", "#7a3b4a")[(i * 2 + j * 3) % 5]}"/>'
                    for i in range(4) for j in range(4))
    gate("sure", phone() + f'<g class="lens"><clipPath id="c"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#c)">{tiles}</g>'
         f'<path stroke="{DAWN}" stroke-width="12" stroke-linecap="round" d="M{x + 30} {y + 30}L{x + 62} {y + 62}"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{GOLD}" stroke-width="7"/>'
         f'<path fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round" opacity=".8" d="M{x - 25} {y - 8}a27 27 0 0 1 17 -18"/></g>')


def cover():
    """Two doors shut in front of the screen, and the star seals them."""
    half, bottom = WIDE // 2, TOP + HIGH

    def leaf(name, x):
        return (f'<g class="{name}"><rect x="{x}" y="{TOP}" width="{half}" height="{HIGH}" fill="{LIGHT}"/><path fill="none" stroke="{LINE}" stroke-width="1.5" '
                f'd="M{x + 7} {bottom - 8}V{TOP + 38}Q{x + 7} {TOP + 18} {x + half / 2} {TOP + 9}Q{x + half - 7} {TOP + 18} {x + half - 7} {TOP + 38}V{bottom - 8}Z{star(9, x + half / 2, TOP + 52)}{star(9, x + half / 2, bottom - 40)}"/></g>')

    middle = TOP + HIGH / 2
    gate("cover", phone(leaf("dl", LEFT) + leaf("dr", LEFT + half))
         + f'<g class="seal"><circle cx="{X}" cy="{middle}" r="34" fill="url(#g)"/><path fill="{DAWN}" d="{star(24, X, middle)}"/><path fill="{DEEP}" d="{star(12, X, middle)}"/></g>')


def road():
    """One stop to the next. Stretched to the height of the step, so its lines keep their width."""
    way = "M50 0C50 14 84 18 84 32S50 46 50 50S16 54 16 68S50 86 50 100"
    line = '<path fill="none" stroke="{}" stroke-width="{}" {} d="' + way + '"/>'
    body = line.format(DAWN, 22, 'opacity=".45"') + line.format("#d9653a", 2.5, 'stroke-dasharray="2 11" stroke-linecap="round"')
    (IMG / "route-road.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" viewBox="0 0 100 100"><style>path{{vector-effect:non-scaling-stroke}}</style>{body}</svg>\n', "utf-8")
    save("route-star", 80, 80, f'<path fill="{DEEP}" d="{star(39, 40, 40)}"/><path fill="none" stroke="{DAWN}" stroke-width="2" d="{star(33, 40, 40)}"/>')


if __name__ == "__main__":
    for draw in (look, pick, sure, cover, road):
        draw()
