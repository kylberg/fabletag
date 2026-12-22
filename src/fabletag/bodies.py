"""Creature bodies, keyed by noun.

Each body defines, in the 128x128 viewBox:
  svg    body markup (classes: b1 = body fill + outline, b2 = secondary fill, ln = line)
  face   (x, y, scale) anchor for the face layer
  top    (x, y) anchor where hats / accessories rest
  behind optional markup drawn before the body (e.g. tentacles)
  detail optional markup drawn after the body but before the face
"""

from typing import TypedDict


class Body(TypedDict, total=False):
    svg: str
    face: tuple[float, float, float]
    top: tuple[float, float]
    behind: str
    detail: str


BODIES: dict[str, Body] = {
    "blob": {
        "svg": '<path class="b1" d="M64 30C92 30 108 52 108 78C108 100 90 110 64 110C38 110 20 100 20 78C20 52 36 30 64 30Z"/>'
        '<ellipse class="hi" cx="40" cy="52" rx="7" ry="4" transform="rotate(-35 40 52)"/>',
        "face": (64, 80, 1.0),
        "top": (64, 31),
    },
    "sprout": {
        "svg": '<path class="b1" d="M64 52C88 52 100 70 100 88C100 104 86 112 64 112C42 112 28 104 28 88C28 70 40 52 64 52Z"/>'
        '<ellipse class="hi" cx="44" cy="68" rx="6" ry="3.5" transform="rotate(-35 44 68)"/>',
        "detail": '<path class="ln" d="M64 53C64 44 64 38 66 32"/>'
        '<path class="b2" d="M66 34C66 20 78 12 92 14C92 28 82 36 66 34Z"/>'
        '<path class="b2" d="M65 40C65 30 56 24 44 26C44 38 52 44 65 40Z"/>',
        "face": (64, 88, 0.95),
        "top": (64, 52),
    },
    "cloud": {
        "svg": '<path class="b1" d="M38 104C22 104 14 88 22 76C14 62 26 46 42 50C46 34 70 28 82 42C96 36 112 48 108 64C122 74 114 104 94 104Z"/>'
        '<ellipse class="hi" cx="50" cy="52" rx="7" ry="4" transform="rotate(-30 50 52)"/>',
        "face": (64, 80, 1.0),
        "top": (64, 38),
    },
    "ghost": {
        "svg": '<path class="b1" d="M28 108V62C28 40 44 24 64 24C84 24 100 40 100 62V108Q94 98 88 104Q82 110 76 104Q70 98 64 104Q58 110 52 104Q46 98 40 104Q34 110 28 108Z"/>'
        '<ellipse class="hi" cx="44" cy="44" rx="6" ry="3.5" transform="rotate(-40 44 44)"/>',
        "face": (64, 64, 1.0),
        "top": (64, 30),
    },
    "jelly": {
        "behind": '<path class="tn" d="M40 78Q34 92 42 100Q48 108 40 116"/>'
        '<path class="tn" d="M56 80Q50 94 58 102Q64 110 56 118"/>'
        '<path class="tn" d="M72 80Q78 94 70 102Q64 110 72 118"/>'
        '<path class="tn" d="M88 78Q94 92 86 100Q80 108 88 116"/>',
        "svg": '<path class="b1" d="M24 76C24 46 42 26 64 26C86 26 104 46 104 76C104 84 98 88 90 88L38 88C30 88 24 84 24 76Z"/>'
        '<ellipse class="hi" cx="44" cy="46" rx="7" ry="4" transform="rotate(-40 44 46)"/>',
        "face": (64, 60, 1.0),
        "top": (64, 30),
    },
    "mushroom": {
        "svg": '<path class="b1" d="M48 112C46 98 48 82 50 72L78 72C80 82 82 98 80 112Z"/>'
        '<path class="b2" d="M14 76C14 44 38 20 64 20C90 20 114 44 114 76C114 81 110 84 105 84L23 84C18 84 14 81 14 76Z"/>'
        '<circle class="hi" cx="40" cy="52" r="7"/><circle class="hi" cx="82" cy="40" r="6"/>'
        '<circle class="hi" cx="96" cy="64" r="5"/><circle class="hi" cx="62" cy="64" r="4"/>',
        "face": (64, 98, 0.7),
        "top": (64, 30),
    },
}
