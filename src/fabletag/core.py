"""Name and SVG generation."""

from __future__ import annotations

import base64
import hashlib
import secrets
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

from .accessories import ACCESSORIES
from .adjectives import ADJECTIVES
from .bodies import BODIES
from .faces import FACES
from .palettes import PALETTES

THEMES = ("light", "dark", "auto")

# CSS rules per class; {c} placeholders are filled from a palette variant.
_RULES = (
    ".bg{{fill:{bg}}}",
    ".pat{{fill:{pat};stroke:{pat}}}",
    ".b1{{fill:{body};stroke:{ink};stroke-width:3;stroke-linejoin:round}}",
    ".b2{{fill:{body2};stroke:{ink};stroke-width:3;stroke-linejoin:round}}",
    ".tn{{fill:none;stroke:{body2};stroke-width:8;stroke-linecap:round}}",
    ".ac{{fill:{accent};stroke:{ink};stroke-width:2.5;stroke-linejoin:round}}",
    ".ln{{fill:none;stroke:{feat};stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}",
    ".ik{{fill:{feat}}}",
    ".hi{{fill:#fff;fill-opacity:.75}}",
    ".ch{{fill:{cheek};fill-opacity:.8}}",
)


@dataclass(frozen=True)
class FableTag:
    """A generated name with its matching avatar."""

    name: str
    svg: str

    def to_svg(self) -> str:
        return self.svg

    def to_data_uri(self) -> str:
        """Base64 `data:` URI, ready for `<img src="...">`."""
        payload = base64.b64encode(self.svg.encode("utf-8")).decode("ascii")
        return f"data:image/svg+xml;base64,{payload}"

    def save(self, path: str | Path) -> Path:
        path = Path(path)
        path.write_text(self.svg, encoding="utf-8")
        return path

    def __str__(self) -> str:
        return self.name


def _css(scope: str, variant: dict[str, str]) -> str:
    return "".join(f"{scope} {r.format(**variant)}" for r in _RULES)


def _style(scope: str, theme: str, palette: dict[str, dict[str, str]]) -> str:
    if theme == "auto":
        dark = _css(scope, palette["dark"])
        return f"{_css(scope, palette['light'])}@media (prefers-color-scheme: dark){{{dark}}}"
    return _css(scope, palette[theme])


def _background(shape: str, pattern: str, uid: str) -> str:
    base = '<circle class="bg" cx="64" cy="64" r="64"/>' if shape == "circle" else '<rect class="bg" width="128" height="128" rx="28"/>'
    clip = ""
    if pattern == "dots":
        dots = "".join(
            f'<circle class="pat" cx="{x}" cy="{y}" r="2.5"/>' for y in range(12, 128, 24) for x in range(12 + (y // 24 % 2) * 12, 128, 24)
        )
        clip = dots
    elif pattern == "stripes":
        clip = "".join(f'<path class="pat" stroke-width="6" d="M{x - 128} 128L{x} 0"/>' for x in range(0, 300, 24))
    if not clip:
        return f'<g data-layer="bg">{base}</g>'
    if shape == "circle":
        clip_shape = '<circle cx="64" cy="64" r="64"/>'
    else:
        clip_shape = '<rect width="128" height="128" rx="28"/>'
    return f'<g data-layer="bg">{base}<clipPath id="{uid}-clip">{clip_shape}</clipPath><g clip-path="url(#{uid}-clip)">{clip}</g></g>'


def _digest(seed: str | int | None) -> bytes:
    if seed is None:
        seed = secrets.token_hex(16)
    return hashlib.sha256(str(seed).encode("utf-8")).digest()


def generate(seed: str | int | None = None, theme: str = "auto", words: int = 3) -> FableTag:
    """Generate a deterministic name and avatar.

    words: 1 = noun, 2 = adjective-noun, 3 = adjective-color-noun.
    The palette is always derived from the seed, even when the color is not in the name.
    """
    if theme not in THEMES:
        raise ValueError(f"theme must be one of {THEMES}, got {theme!r}")
    if words not in (1, 2, 3):
        raise ValueError("words must be 1, 2 or 3")

    d = _digest(seed)
    adjective = list(ADJECTIVES)[d[0] % len(ADJECTIVES)]
    color = list(PALETTES)[d[1] % len(PALETTES)]
    noun = list(BODIES)[d[2] % len(BODIES)]
    shape = ("square", "circle")[d[3] % 2]
    pattern = ("none", "dots", "stripes")[d[4] % 3]

    parts = {1: [noun], 2: [adjective, noun], 3: [adjective, color, noun]}[words]
    name = "-".join(parts)

    mood = ADJECTIVES[adjective]
    body = BODIES[noun]
    fx, fy, fs = body["face"]
    tx, ty = body["top"]

    uid = "ft-" + d[:4].hex()
    layers = [
        _background(shape, pattern, uid),
        f'<g data-layer="body">{body.get("behind", "")}{body["svg"]}{body.get("detail", "")}</g>',
        f'<g data-layer="face" transform="translate({fx} {fy}) scale({fs})">{FACES[mood.face]}</g>',
    ]
    if mood.accessory:
        layers.append(f'<g data-layer="accessory" transform="translate({tx} {ty + 3})">{ACCESSORIES[mood.accessory]}</g>')

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" id="{uid}" viewBox="0 0 128 128" width="128" height="128" '
        f'role="img" aria-label="{escape(name)}">'
        f"<title>{escape(name)}</title>"
        f"<style>{_style('#' + uid, theme, PALETTES[color])}</style>"
        + "".join(layers)
        + "</svg>"
    )
    return FableTag(name=name, svg=svg)
