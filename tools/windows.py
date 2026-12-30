#!/usr/bin/env python3
"""Draws the windows of the part "Who is it for?": who lives in the fortress, the frame around them, and the shutters.

Usage: windows.py     (writes into site/assets/img; site.css places them, motion.css opens the shutters)

The family is the one of the app: ui/opening/Family.kt and Room.kt. What moves by itself inside a picture stands still for
people who asked for less motion.
"""
from patterns import save, star

SKIN, INK, CREAM, DAWN, GOLD = "#c98e6b", "#4a2430", "#fff3dc", "#ffb48f", "#ffd48f"
W, H = 360, 420
WAY = "M22 420V170C22 92 92 36 180 14C268 36 338 92 338 170V420Z"
STYLE = """<style>@media (prefers-reduced-motion:no-preference){.sw{animation:s 5s ease-in-out infinite alternate}.up{animation:u 4s ease-in-out infinite}
.gl{animation:g 3.500s ease-in-out infinite alternate}.wv{animation:w 1.200s ease-in-out infinite alternate}.do{animation:d 6s ease-in-out infinite}}
.sw,.wv{transform-box:fill-box;transform-origin:50% 100%}@keyframes s{from{transform:rotate(-1.200deg)}to{transform:rotate(1.200deg)}}@keyframes u{0%{opacity:0;transform:translateY(8px)}40%{opacity:.8}100%{opacity:0;transform:translateY(-14px)}}
@keyframes g{from{opacity:.65}to{opacity:1}}@keyframes w{from{transform:rotate(-4deg)}to{transform:rotate(6deg)}}@keyframes d{0%,100%{opacity:.7}50%{opacity:1}}</style>"""
DEFS = ('<defs><radialGradient id="l"><stop stop-color="#fff3dc" stop-opacity=".95"/><stop offset="1" stop-color="#fff3dc" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="p"><stop stop-color="#c8fff0" stop-opacity=".6"/><stop offset="1" stop-color="#c8fff0" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="k"><stop stop-color="#050f12" stop-opacity=".9"/><stop offset="1" stop-color="#050f12" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="w" x2="0" y2="1"><stop stop-color="#f7b27c"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient>'
        '<linearGradient id="n" x2="0" y2="1"><stop stop-color="#0f2e33"/><stop offset="1" stop-color="#1c4a50"/></linearGradient>'
        '<linearGradient id="d" x2="0" y2="1"><stop stop-color="#f7a58a"/><stop offset=".7" stop-color="#ffe0b4"/></linearGradient></defs>')
FACE = f'<path d="M-5.500 -58Q-3.500 -56 -1.500 -58M1.500 -58Q3.500 -56 5.500 -58M-3 -52.500Q0 -49.500 3 -52.500" fill="none" stroke="{INK}" stroke-width="1.100" stroke-linecap="round"/>'
HEAD = f'<circle cy="-57" r="10.500" fill="{SKIN}"/>'
BEARD = (HEAD + f'<path fill="{INK}" d="M-10.500 -57C-11 -46 -6 -43 0 -43C6 -43 11 -46 10.500 -57Q8 -54.500 4.500 -54.500Q0 -56 -4.500 -54.500Q-8 -54.500 -10.500 -57Z"/>'
         f'<path fill="{SKIN}" d="M-4 -52.500Q0 -47.500 4 -52.500Q0 -54 -4 -52.500Z"/>')
CAP = '<path fill="{0}" d="M-11 -61Q-10 -71 0 -71Q10 -71 11 -61Q0 -65 -11 -61Z"/>'
HAIR = f'<path fill="{INK}" d="M-11 -56Q-13 -71 0 -71Q13 -71 11 -56Q8 -63 1 -63Q-7 -62 -11 -56Z"/>'


def scarf(colour):
    return (f'<path fill="{colour}" d="M-15 -39C-18 -60 -13 -72 0 -72C13 -72 18 -60 15 -39Q0 -31 -15 -39Z"/>'
            f'<ellipse cy="-56.500" rx="8.500" ry="9.500" fill="{SKIN}"/>')


def person(x, y, scale, lean, robe, lap, head, arms, face=FACE, moves="sw"):
    return (f'<g transform="translate({x} {y}) rotate({lean}) scale({scale})"><g class="{moves}"><path fill="{robe}" d="M-21 2C-24 -30 -17 -45 0 -45C17 -45 24 -30 21 2Z"/>'
            f'<path fill="{lap}" d="M-22 -4Q0 -12 22 -4L25 20Q0 27 -25 20Z"/>{head}{face}{arms}</g></g>')


def arm(colour, side, x, y, moves=""):
    return (f'<g class="{moves}"><path stroke="{colour}" stroke-width="8" stroke-linecap="round" d="M{17 * side} -31L{x} {y}"/>'
            f'<circle cx="{x}" cy="{y}" r="3.600" fill="{SKIN}"/></g>')


def device(width, height, hands):
    return (f'<circle class="gl" cy="-26" r="26" fill="url(#p)"/>{hands}<rect x="{-width / 2}" y="{-13 - height}" width="{width}" height="{height}" rx="2" fill="#14363a"/>'
            f'<path stroke="#d9fff6" stroke-width="1.600" d="M{-width / 2 + 2} {-13 - height}H{width / 2 - 2}"/><path fill="{DAWN}" d="{star(3.2, 0, -13 - height / 2)}"/>')


def lantern(x, y, scale):
    return (f'<circle class="gl" cx="{x}" cy="{y + 18 * scale}" r="{52 * scale}" fill="url(#l)"/><g transform="translate({x} {y}) scale({scale})"><path stroke="{INK}" stroke-width="1.500" d="M0 0V-80"/>'
            f'<path fill="#a2482f" d="M-5 0H5L10 10L6 28H-6L-10 10ZM-3 28H3L0 34Z"/><path fill="{CREAM}" d="M-3.500 4H3.500L6 11L3.500 24H-3.500L-6 11Z"/></g>')


def rug(top):
    return f'<path fill="#a2482f" d="M0 {top}h360V420H0z"/><path stroke="{DAWN}" stroke-width="3" stroke-dasharray="11 9" d="M0 {top + 10}H360"/>'


def steam(x, y):
    return f'<path class="up" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round" d="M{x} {y}q-6 -8 0 -15t0 -15"/>'


def scene(name, body):
    save(f"window-{name}", W, H, STYLE + DEFS + body)


def focus():
    """Someone who studies. The phone lies face down, with the star of Hisn on it."""
    shelf = ""
    for y, books in ((176, ((58, 15, 46, "#0e6469"), (75, 11, 38, "#a2482f"), (88, 17, 50, "#6d3540"), (107, 10, 40, CREAM))),
                     (196, ((252, 13, 42, "#6d3540"), (267, 17, 50, "#0e7a80"), (286, 11, 36, CREAM)))):
        shelf += "".join(f'<path fill="{c}" d="M{x} {y - h}h{w}v{h}h{-w}z"/>' for x, w, h, c in books)
        shelf += f'<path fill="{INK}" d="M{books[0][0] - 12} {y}h{94 if y == 176 else 74}v6h{-94 if y == 176 else -74}z"/>'
    robe = "#0f4a50"
    book = f'<path fill="{CREAM}" stroke="{INK}" stroke-width="1" d="M0 -9Q-12 -16 -25 -11V6Q-12 1 0 7Q12 1 25 6V-11Q12 -16 0 -9Z"/><path stroke="{INK}" stroke-opacity=".5" d="M0 -9V7M-20 -7Q-12 -10 -5 -6M-20 -2Q-12 -5 -5 -1M5 -6Q12 -10 20 -7M5 -1Q12 -5 20 -2" fill="none"/>'
    scene("focus", f'<path fill="url(#w)" d="M0 0h360v420H0z"/>{shelf}<circle class="gl" cx="96" cy="256" r="120" fill="url(#l)"/>'
          + person(182, 322, 2.15, 0, robe, "#0a3a40", HEAD + HAIR, arm(robe, -1, -21, -8) + arm(robe, 1, 21, -8) + book)
          + f'<path fill="#6d3540" d="M0 344h360v14H0z"/><path fill="{INK}" d="M0 358h360v62H0z"/>'
          f'<path fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" d="M70 342V282L98 250"/><path fill="{INK}" d="M50 338h40v7h-40z"/><path fill="#a2482f" d="M84 232L118 262L92 284Q70 262 84 232Z"/>'
          f'<g transform="translate(286 337)"><path fill="#14363a" d="M-30 -6q0 -4 4 -4h52q4 0 4 4v7h-60z"/><path fill="{DAWN}" d="{star(5, 0, -4)}"/></g>'
          f'<path fill="#0e6469" d="M252 312h70v11h-70z"/><path fill="{DAWN}" d="M258 301h58v11h-58z"/>')


def married():
    """Two who turn to each other over a glass of tea. Their phones lie on the table."""
    man, woman = "#0f4a50", "#7a3b4a"
    glass = lambda x, y: f'<path fill="#a2482f" d="M{x - 3} {y - 9}h6l-.8 9h-4.400z"/><path fill="{CREAM}" fill-opacity=".7" d="M{x - 3.200} {y - 11}h6.400l-.2 3h-6z"/>'
    look = lambda s: f'<g transform="translate({1.8 * s} 0)">{FACE}</g>'
    pot = (f'<path fill="{GOLD}" d="M160 352Q154 326 170 318H190Q206 326 200 352Z"/><path fill="{GOLD}" d="M172 318Q180 302 188 318Z"/><circle fill="{GOLD}" cx="180" cy="306" r="4"/>'
           f'<path fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" d="M201 342Q216 336 218 318M159 326Q142 324 146 340Q148 348 158 346"/><path fill="#a2482f" d="{star(9, 180, 336)}"/>')
    phones = "".join(f'<g transform="translate({x} 352) rotate({r})"><path fill="#14363a" d="M-19 -7q0 -3 3 -3h32q3 0 3 3v5h-38z"/><path fill="{DAWN}" d="{star(3.600, 0, -5)}"/></g>' for x, r in ((74, -2), (288, 2)))
    scene("married", f'<path fill="url(#w)" d="M0 0h360v420H0z"/><path fill="#efa06e" d="{star(24, 78, 176)}{star(24, 282, 176)}"/>' + lantern(180, 104, 1.900)
          + '<path fill="#1b5a5f" d="M20 380V262Q20 222 60 222H300Q340 222 340 262V380Z"/><path fill="#23696d" d="M20 318h320v60H20z"/>'
          + person(116, 318, 2.05, 5, man, "#0a3a40", BEARD + CAP.format(CREAM), arm(man, -1, -12, -10) + arm(man, 1, 19, -16) + glass(19, -17), look(1))
          + person(244, 318, 2.0, -5, woman, "#642e3c", scarf(CREAM), arm(woman, 1, 12, -10) + arm(woman, -1, -19, -16) + glass(-19, -17), look(-1))
          + steam(150, 250) + steam(210, 250) + pot + phones
          + f'<path fill="#8e4a50" d="M44 352h272v12H44z"/><path fill="{INK}" d="M64 364h14l-8 56h-14zM282 364h14l8 56h-14z"/>')


def family():
    father, mother, girl = "#0f4a50", "#7a3b4a", "#e98d74"
    room = (f'<path fill="#a2482f" d="M-80 -14h160v14h-160z"/><path stroke="{DAWN}" stroke-width="1.500" stroke-dasharray="5 4" d="M-80 -9H80"/>'
            '<path fill="#1b5a5f" d="M-74 -14V-58Q-74 -78 -56 -78H56Q74 -78 74 -58V-14Z"/><path fill="#0e6469" d="M-78 -12V-42Q-78 -50 -71 -50Q-64 -50 -64 -42V-12ZM78 -12V-42Q78 -50 71 -50Q64 -50 64 -42V-12Z"/><path fill="#23696d" d="M-74 -30h148v18h-148z"/>')
    hold = lambda c, w: arm(c, -1, -w, -15) + arm(c, 1, w, -15)
    scene("family", f'<path fill="url(#w)" d="M0 0h360v420H0z"/><path fill="#efa06e" d="{star(24, 82, 172)}{star(24, 278, 172)}"/>' + lantern(180, 92, 2.050)
          + '<g transform="translate(180 418) scale(2.120)">' + room
          + person(-43, -32, 1.02, 4, father, "#0a3a40", BEARD + CAP.format(CREAM), arm(father, -1, -9, -13) + arm(father, 1, 30, -22))
          + person(43, -32, 1, -4, mother, "#642e3c", scarf(CREAM), device(13, 17, hold(mother, 8)))
          + person(13, -26, .7, 3, girl, "#c96c55", scarf(GOLD), arm(girl, 1, 24, -48, "wv") + arm(girl, -1, -20, -18))
          + person(-13, -26, .72, -2, CREAM, "#3f7f83", HEAD + HAIR, device(30, 20, hold(CREAM, 13))) + '</g>')


def weak():
    """Alone at night, with the phone. A dome of light closes around, and what is dark stays outside."""
    robe = "#3f7f83"
    calm = FACE.replace("M-3 -52.500Q0 -49.500 3 -52.500", "M-2.500 -51.500Q0 -50.500 2.500 -51.500")
    dome = "M50 384C50 220 104 122 180 122S310 220 310 384"
    # Shadows that drift up to the light and get no further.
    # Shadows that drift up to the light and get no further.
    dark = "".join(f'<circle class="do" style="animation-delay:{-i * 1.300}s" cx="{x}" cy="{y}" r="{r}" fill="url(#k)"/>' for i, (x, y, r) in enumerate(((16, 226, 62), (344, 214, 66), (30, 326, 48), (334, 322, 50), (92, 112, 46))))
    stars = "".join(f'<path class="gl" style="animation-delay:{-i * .7}s" fill="{CREAM}" d="{star(r, x, y)}"/>' for i, (x, y, r) in enumerate(((120, 60, 3), (176, 44, 2.500), (92, 118, 2.500), (150, 92, 2), (206, 78, 3))))
    scene("weak", f'<path fill="url(#n)" d="M0 0h360v420H0z"/>{stars}<path fill="{CREAM}" d="M262 74a24 24 0 1 0 18 36a19 19 0 1 1 -18 -36z"/>{dark}'
          f'<path fill="{GOLD}" fill-opacity=".13" d="{dome}Z"/><path class="do" fill="none" stroke="{GOLD}" stroke-opacity=".3" stroke-width="13" d="{dome}"/><path fill="none" stroke="{CREAM}" stroke-width="2.500" d="{dome}"/>'
          f'<path fill="{INK}" d="M34 352Q34 340 46 340H314Q326 340 326 352V420H34Z"/><path fill="#6d3540" d="M34 362h292v12H34z"/><path fill="{CREAM}" fill-opacity=".85" d="M56 340Q52 318 74 318H112Q126 318 122 340Z"/>'
          + person(186, 328, 2.100, 0, robe, "#2b5f63", HEAD + HAIR, device(15, 22, arm(robe, -1, -9, -17) + arm(robe, 1, 9, -17)), calm)
          + f'<path fill="{INK}" d="M0 408h360v12H0z"/>')


def again():
    """On the terrace at sunrise, seen from behind, with hands raised."""
    robe = CREAM
    sleeve = lambda s: f'<path stroke="#e8d6b8" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none" d="M{16 * s} -31L{26 * s} -25L{19 * s} -44"/><circle cx="{19 * s}" cy="-47" r="3.600" fill="{SKIN}"/>'
    birds = '<path class="sw" fill="#4a2430" d="M92 118q10 -10 17 0q7 -10 17 0q-10 -4 -17 4q-7 -8 -17 -4zM130 88q8 -8 14 0q6 -8 14 0q-8 -3 -14 3q-6 -6 -14 -3z"/>'
    rays = "".join(f'<path d="M180 214L{x} -60h44z"/>' for x in (-160, -60, 40, 134, 226, 330, 440))
    scene("again", f'<path fill="url(#d)" d="M0 0h360v420H0z"/><g class="gl" fill="{CREAM}" fill-opacity=".17">{rays}</g><circle fill="{CREAM}" fill-opacity=".4" cx="180" cy="214" r="92"/><circle fill="{CREAM}" cx="180" cy="214" r="62"/>{birds}'
          '<path fill="#e98d74" d="M0 250C70 222 130 256 190 240S310 226 360 246V420H0z"/><path fill="#d27a68" d="M0 282C90 254 170 292 240 280S330 262 360 274V420H0z"/>'
          f'<path fill="#8e4a50" d="M0 330h360v90H0z"/><path fill="#6d3540" d="M0 330h360v9H0z"/>'
          f'<path fill="#0e6469" d="M104 352h152l34 68H70z"/><path fill="none" stroke="{GOLD}" stroke-width="3" d="M114 360h132l26 54H88z"/>'
          + person(180, 352, 1.950, 0, robe, "#ecdcc0", sleeve(-1) + sleeve(1) + f'<circle cy="-57" r="10.500" fill="{SKIN}"/><path fill="#0e6469" d="M-11.500 -54Q-12 -71 0 -71Q12 -71 11.500 -54Q0 -58 -11.500 -54Z"/>', "", face=""))


def frame():
    """Laid over each picture: the stone around it, a rim of lobes, and the sill."""
    save("window-frame", W, 440, f'<path fill="#6d3540" fill-rule="evenodd" d="M2 420V168C2 82 80 24 180 0C280 24 358 82 358 168V420ZM22 420V170C22 92 92 36 180 14C268 36 338 92 338 170V420Z"/>'
         f'<path fill="none" stroke="{DAWN}" stroke-width="2" d="M12 420V169C12 87 86 30 180 7C274 30 348 87 348 169V420"/><path fill="none" stroke="{INK}" stroke-width="3" stroke-opacity=".6" d="{WAY}"/>'
         f'<path fill="#8e4a50" d="M0 416h360v24H0z"/><path fill="{DAWN}" d="M0 416h360v3H0z"/><path fill="{INK}" fill-opacity=".45" d="{"".join(star(6, x, 430) for x in range(18, 360, 27))}"/>')
    save("window-shape", W, H, f'<path d="{WAY}"/>')


def shutter():
    """The left one: a wooden lattice of stars, as in a mashrabiya. The right one is its mirror."""
    # Mirrored in a file of its own, because the shutter itself is turned by the animation.
    lattice = "".join(star(15, x, y) for y in range(24, 420, 36) for x in range(34, 180, 36))
    body = (f'<path fill="{INK}" d="M0 0h180v420H0z"/><path fill="#6d3540" d="{lattice}"/><path fill="{GOLD}" fill-opacity=".55" d="{"".join(star(5, x, y) for y in range(24, 420, 36) for x in range(34, 180, 36))}"/>'
         f'<path fill="none" stroke="#6d3540" stroke-width="10" d="M5 0V420M175 0V420"/><path fill="{DAWN}" d="M160 226a6 6 0 1 1 .1 0z"/>')
    save("window-shutter", 180, H, body)
    save("window-shutter-right", 180, H, f'<g transform="matrix(-1 0 0 1 180 0)">{body}</g>')


def bricks():
    """A few stones that show in the wall."""
    stones = "".join(f"M{x} {y}h{w}v18h-{w}z" for x, y, w in ((14, 20, 54), (74, 20, 40), (40, 44, 58), (214, 96, 56), (240, 120, 44), (276, 96, 30), (96, 176, 50), (120, 200, 60), (300, 216, 44), (268, 240, 58)))
    save("bricks", 360, 280, f'<path fill="#46303c" d="{stones}"/>')


if __name__ == "__main__":
    for draw in (focus, married, family, weak, again, frame, shutter, bricks):
        draw()
