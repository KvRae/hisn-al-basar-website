#!/usr/bin/env python3
"""Draws what stands on the stairs of the part "It starts with one look": a door full of light on the first step, and on the last a heart
that hurts. The steps themselves are the list in the page, see site.css.

Usage: stairs.py     (writes step-door.svg and step-heart.svg into site/assets/img)
"""
from patterns import save
from windows import CREAM, HAIR, HEAD, arm, person

STYLE = """<style>@media (prefers-reduced-motion:no-preference){.gl{animation:g 3.5s ease-in-out infinite alternate}
.be{transform-box:fill-box;transform-origin:50% 50%;animation:b 2.6s ease-in-out infinite}}
@keyframes g{from{opacity:.6}to{opacity:1}}@keyframes b{0%,60%,100%{transform:none}30%{transform:scale(1.08)}}</style>"""


def glow(name, colour, strength):
    return (f'<radialGradient id="{name}"><stop stop-color="{colour}" stop-opacity="{strength}"/>'
            f'<stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient>')


def door():
    boy = person(92, 172, 1.05, 0, CREAM, "#3f7f83", HEAD + HAIR, arm(CREAM, -1, -10, -12) + arm(CREAM, 1, 10, -12))
    save("step-door", 200, 200, STYLE + "<defs>" + glow("l", "#ffd9a0", .7)
         + '<linearGradient id="d" x2="0" y2="1"><stop stop-color="#f7a58a"/><stop offset="1" stop-color="#ffe0b4"/></linearGradient></defs>'
         '<circle class="gl" cx="100" cy="104" r="100" fill="url(#l)"/>'
         '<path fill="#6d3540" d="M36 200V84C36 46 68 22 100 10C132 22 164 46 164 84V200z"/>'
         '<path fill="url(#d)" d="M47 200V88C47 56 74 35 100 25C126 35 153 56 153 88V200z"/>'
         f'<circle cx="122" cy="82" r="17" fill="{CREAM}"/>' + boy)


def heart():
    save("step-heart", 200, 160, STYLE + "<defs>" + glow("r", "#c04a4a", .55) + "</defs>"
         '<circle cx="100" cy="82" r="78" fill="url(#r)"/><g class="be"><path fill="#a34450" d="M100 132C64 101 52 84 52 67C52 50 64 40 77 40'
         'C87 40 95 45 100 54C105 45 113 40 123 40C136 40 148 50 148 67C148 84 136 101 100 132z"/>'
         '<path fill="none" stroke="#26121c" stroke-width="4" stroke-linejoin="round" d="M100 54l-9 17l15 13l-12 17l6 31"/></g>')


if __name__ == "__main__":
    door()
    heart()
