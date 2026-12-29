#!/usr/bin/env python3
"""Draws the view through the gate: a day in the desert, with a caravan on its way to an oasis.

Usage: desert.py     (writes into index.html and en/index.html)

site/assets/motion.css moves it: scrolling is the day, from sunrise to sunset.
"""
import math
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DARK, CLOTH, CREAM, PALM = "#4a2430", "#ffb48f", "#fff3dc", "#1c4a50"
# The caravan walks on this line: motion.css has the same one in .caravan > g.
RIDGE = "M-200 740C100 690 330 690 560 716C760 739 880 780 1080 780"


def leg(x, kind):
    return (f'<path class="leg {kind}" d="M{x - 4.5} -44H{x + 4.5}C{x + 4} -30 {x + 2.2} -24 {x + 2.2} -19L{x + 1.7} -3'
            f'L{x + 4.5} 1H{x - 3}L{x - 1.7} -3L{x - 2} -19C{x - 2.2} -24 {x - 4} -30 {x - 4.5} -44Z"/>')


def camel(load):
    """Looks to the right and stands on 0 0."""
    body = ("M-32 -44C-34 -54 -25 -58 -18 -60C-12 -62 -9 -75 -2 -75C5 -75 8 -63 15 -58C21 -54 26 -54 29 -60"
            "C32 -67 32 -77 37 -82L37 -86L41 -83C44 -83 46 -82 48 -81L57 -77C60 -76 60 -72 57 -71L48 -71"
            "C44 -70 43 -64 41 -57C38 -46 31 -38 20 -36C8 -33 -12 -33 -22 -35C-28 -36 -31 -39 -32 -44Z")
    return (f'<g fill="{DARK}"><g opacity=".75">{leg(-19, "one")}{leg(20, "two")}</g>{leg(-25, "two")}{leg(14, "one")}'
            f'<path d="{body}"/><path fill="none" stroke="{DARK}" stroke-width="1.8" stroke-linecap="round" d="M-31 -47C-36 -42 -36 -34 -34 -29"/></g>'
            f'{load}')


BLANKET = (f'<path fill="{CLOTH}" d="M-15 -61C-10 -64 -8 -76 -2 -76C5 -76 7 -65 12 -61L11 -41H-15Z"/>'
           f'<path fill="none" stroke="{DARK}" stroke-width="1.6" stroke-dasharray="3 2.500" d="M-15 -46H11"/>'
           f'<path stroke="{CREAM}" stroke-width="1.6" d="M-15 -51H11"/>')
RIDER = (f'<path fill="#a2482f" d="M-12 -62C-12 -78 -9 -92 -2 -93C5 -92 8 -79 10 -66L12 -52H4L0 -64Z"/>'
         f'<circle fill="{DARK}" cx="-1.5" cy="-98" r="5"/>'
         f'<path fill="{CLOTH}" d="M4.500 -100C3 -106 -6 -107 -8 -100C-10 -95 -14 -91 -18 -89C-11 -87 -6 -90 -4 -94C-3 -98 0 -100 4.500 -100Z"/>')
# A litter with a roof, as women and children travelled.
LITTER = (f'<path fill="{PALM}" d="M-18 -66C-19 -88 -12 -98 -2 -100C8 -98 15 -88 14 -66Z"/>'
          f'<path fill="none" stroke="{CLOTH}" stroke-width="1.6" d="M-18 -72H14M-2 -100V-66M-11 -96C-13 -86 -13 -76 -12 -66M7 -96C9 -86 9 -76 8 -66"/>'
          f'<circle fill="{CLOTH}" cx="-2" cy="-102" r="2.200"/>')
PACKS = (f'<path fill="{CREAM}" d="M-19 -62C-20 -68 -15 -70 -11 -69L-9 -46C-14 -44 -19 -46 -20 -50Z"/>'
         f'<path fill="{PALM}" d="M3 -68C8 -71 15 -69 16 -63L16 -49C14 -44 6 -44 3 -47Z"/>'
         f'<path fill="{CLOTH}" d="M-12 -72C-12 -80 6 -81 7 -73L6 -66H-11Z"/>')


def walker(robe, staff=True):
    stick = f'<path stroke="{DARK}" stroke-width="1.8" stroke-linecap="round" d="M11 -46L15 1"/>' if staff else ""
    return (f'{stick}<path class="leg one" fill="{DARK}" d="M-3 -16H2L1.500 -2L5 1H-2Z"/><path class="leg two" fill="{DARK}" d="M-3 -16H2L1.500 -2L5 1H-2Z"/>'
            f'<path fill="{robe}" d="M-3 -47C4 -48 6 -42 7 -34L9 -6C3 -3 -6 -3 -11 -6C-9 -20 -10 -44 -3 -47Z"/>'
            f'<path fill="{robe}" stroke="{DARK}" stroke-width=".8" d="M-1 -43C4 -42 9 -36 13 -33L12 -29C6 -31 1 -34 -2 -37Z"/>'
            f'<circle fill="{DARK}" cx="1" cy="-52" r="4.500"/>'
            f'<path fill="{CREAM}" d="M6.500 -54C5 -60 -3 -61 -5 -54C-6 -49 -10 -45 -15 -44C-9 -40 -3 -43 -1 -48C0 -52 3 -54 6.500 -54Z"/>'
            f'<path stroke="{DARK}" stroke-width="1.4" d="M-4.500 -56.500L6 -55.500"/>')


def rope(length):
    return f'<path fill="none" stroke="{DARK}" stroke-width="1.1" d="M55 -73C{30 + length / 2:.0f} -46 {length - 14} -44 {length} -46"/>'


def palm(x, y, high, lean, size):
    top_x, top_y = x + lean, y - high
    leaves = ""
    for i, angle in enumerate((-172, -146, -118, -90, -62, -34, -8, 16, 164)):
        a, l = math.radians(angle), size * (1, 1.05, .95, .8, .95, 1.05, 1, .8, .8)[i]
        ex, ey = l * math.cos(a), l * math.sin(a) + l * .42
        mx, my = l * .55 * math.cos(a), l * .75 * math.sin(a) - l * .12
        leaves += (f"M0 0Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}Q{mx * .9:.1f} {my + l * .22:.1f} 0 0Z")
    w = high / 22
    return (f'<path fill="{DARK}" d="M{x - w:.1f} {y}Q{x + lean * .2:.1f} {y - high * .6:.1f} {top_x - w * .5:.1f} {top_y}H{top_x + w * .5:.1f}'
            f'Q{x + lean * .35 + w:.1f} {y - high * .5:.1f} {x + w * 1.3:.1f} {y}Z"/>'
            f'<g transform="translate({top_x} {top_y})"><g class="sway"><path fill="{PALM}" d="{leaves}"/>'
            f'<path fill="{CLOTH}" d="M-4 1a2.600 2.600 0 1 0 4 3a2.600 2.600 0 1 0 4 -3Z"/></g></g>')


def tent(x, y, k):
    return (f'<g transform="translate({x} {y}) scale({k})"><path fill="{DARK}" d="M-62 0L-44 -24Q-30 -26 -22 -40Q-8 -30 4 -44Q18 -30 30 -38Q38 -25 50 -22L66 0Z"/>'
            f'<path fill="{CLOTH}" d="M-8 0L-1 -27Q4 -31 9 -27L18 0Z" class="lamp"/><path fill="none" stroke="{CREAM}" stroke-width="1.800" stroke-dasharray="6 3" d="M-48 -17Q0 -24 54 -15"/>'
            f'<path stroke="{DARK}" stroke-width="1" d="M-44 -24L-74 1M50 -22L78 1"/></g>')


def star(radius, x, y):
    dent = radius * .45
    return "M" + "L".join(f"{x + r * math.cos(i * math.pi / 8):.1f} {y + r * math.sin(i * math.pi / 8):.1f}"
                          for i in range(16) for r in [radius if i % 2 == 0 else dent]) + "Z"


def sky(name, *stops):
    return (f'<linearGradient id="{name}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="760">'
            + "".join(f'<stop offset="{at}" stop-color="{colour}"/>' for at, colour in stops) + "</linearGradient>")


def land():
    everywhere = "M-3000-3000H4600V4000H-3000z"
    birds = "".join(f'<path d="M{x} {y}q7 -7 12 0q5 -7 12 0q-7 -3 -12 3q-5 -6 -12 -3z"/>' for x, y in ((0, 0), (34, 14), (-30, 18), (64, 32)))
    figures = [walker("#0e6469"), camel(BLANKET + RIDER) + rope(80), camel(BLANKET + LITTER) + rope(64), camel(BLANKET + PACKS) + rope(64),
               walker("#a2482f", staff=False)]
    caravan = "".join(f'<g><g transform="scale(1.150)">{f}</g></g>' for f in figures)
    oasis = (
        '<ellipse fill="#8a4a52" cx="968" cy="803" rx="104" ry="15"/><ellipse class="water" fill="#8fc7c4" cx="968" cy="801" rx="92" ry="11"/>'
        f'<path class="glint" fill="none" stroke="{CREAM}" stroke-width="2" stroke-linecap="round" d="M915 799h34M962 804h46M1002 797h22"/>'
        + palm(903, 797, 118, -16, 50) + palm(1012, 790, 150, 18, 58) + palm(1040, 794, 104, 26, 46) + tent(1150, 792, 1)
        + f'<g fill="{PALM}"><path d="M880 803q-4 -16 -12 -20q12 2 15 12q2 -14 10 -18q-4 12 -3 20q6 -8 13 -9q-8 6 -10 15z"/><path d="M1052 806q-4 -16 -12 -20q12 2 15 12q2 -14 10 -18q-4 12 -3 20q6 -8 13 -9q-8 6 -10 15z"/></g>')
    return f'''<svg class="land" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
        <defs>{sky("sky", (0, "#f7a58a"), (.92, "#ffd7a6"))}{sky("noon", (0, "#b4dad3"), (.9, "#fff3dc"))}{sky("sunset", (0, "#d97a63"), (.55, "#fb9f6d"), (.9, "#ffd48f"))}{sky("dark", (0, "#0f2e33"), (.5, "#1c4a50"), (.75, "#4f525b"), (.97, "#c9806f"))}<radialGradient id="fire"><stop stop-color="#ffd48f" stop-opacity=".9"/><stop offset="1" stop-color="#ffb48f" stop-opacity="0"/></radialGradient></defs>
        <path fill="url(#sky)" d="{everywhere}"/><path class="noon" fill="url(#noon)" d="{everywhere}"/><path class="sunset" fill="url(#sunset)" d="{everywhere}"/>
        <!-- Nothing may ever lie over the verse, which stands between 130 and 460. Only the sun passes behind it. -->
        <g class="stars" fill="{CREAM}"><path d="{star(9, 590, 102)}{star(6, 700, 72)}{star(5, 830, 108)}{star(7, 920, 74)}{star(8, 250, 230)}{star(6, 1330, 200)}{star(5, 180, 110)}{star(7, 1430, 90)}"/><path d="M1008 66a25 25 0 1 0 16 38a20.500 20.500 0 1 1 -16 -38z"/></g>
        <g class="sun"><circle fill="#fff3dc" fill-opacity=".28" cx="800" cy="500" r="150"/><circle class="disc" fill="#fff3dc" cx="800" cy="500" r="100"/></g>
        <g class="birds" fill="{DARK}">{birds}</g>
        <g class="night"><path fill="url(#dark)" d="{everywhere}"/><g fill="{CREAM}"><path d="{star(9, 590, 102)}{star(6, 700, 72)}{star(5, 830, 108)}{star(7, 920, 74)}{star(8, 250, 230)}{star(6, 1330, 200)}{star(5, 180, 110)}{star(7, 1430, 90)}"/><path d="M1008 66a25 25 0 1 0 16 38a20.500 20.500 0 1 1 -16 -38z"/></g></g>
        <path class="far" fill="#e98d74" d="M-3000 690H-100C160 560 420 600 700 680S1240 760 1700 610H4600V4000H-3000z"/>
        <g class="mid"><path fill="#d27a68" d="{RIDGE.replace("M", "M-3000 740H", 1).replace("H-200 740", "H-200")}C1300 780 1500 700 1900 720H4600V4000H-3000z"/>
          <g class="caravan">{caravan}</g>{oasis}</g>
        <g transform="translate(0 50)"><path class="near" fill="#b8655f" d="M-3000 800H-100C260 680 560 760 840 800S1340 800 1700 720H4600V4000H-3000z"/>
        <path class="near" fill="#ffd9b0" d="M560 1400C590 1150 625 1070 640 1010C660 930 850 930 830 870C815 830 760 840 785 792C792 832 925 822 935 890C942 945 820 950 810 1010C815 1070 850 1150 900 1400z"/></g>
        <path class="evening" fill="#5b2348" d="M-3000 690H-100C160 560 420 600 700 680S1240 760 1700 610H4600V4000H-3000z"/>
        <circle class="glow" fill="url(#fire)" cx="1155" cy="778" r="70"/>
        <g class="night"><path class="far" fill="#1d1630" fill-opacity=".62" d="M-3000 690H-100C160 560 420 600 700 680S1240 760 1700 610H4600V4000H-3000z"/><circle fill="url(#fire)" cx="1155" cy="778" r="70"/></g>
      </svg>'''


def main():
    for file in (SITE / "index.html", SITE / "en/index.html"):
        old = file.read_text("utf-8")
        new, found = re.subn(r'<svg class="land".*?</svg>', lambda _: re.sub(r"(\.\d*?[1-9])0+(?=\D)", r"\1", land()), old, flags=re.S)
        if found != 1:
            raise SystemExit(f"{file} needs exactly one view")
        file.write_text(new, "utf-8")


if __name__ == "__main__":
    main()
