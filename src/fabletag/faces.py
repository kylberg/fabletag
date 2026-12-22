"""Facial expressions, drawn around (0, 0); the body anchors and scales them.

Classes: ln = feature line, ik = feature fill, hi = highlight, ch = blush.
"""

_CHEEKS = '<ellipse class="ch" cx="-23" cy="11" rx="5" ry="3.5"/><ellipse class="ch" cx="23" cy="11" rx="5" ry="3.5"/>'


def _eye(x: float, r: float = 4.5, hx: float = 1.5) -> str:
    return (
        f'<circle class="ik" cx="{x}" cy="0" r="{r}"/>'
        f'<circle class="hi" cx="{x + hx}" cy="{-r / 2}" r="{r / 3:.1f}"/>'
    )


FACES: dict[str, str] = {
    "sleepy": (
        '<path class="ln" d="M-19 0Q-13 6 -7 0"/><path class="ln" d="M7 0Q13 6 19 0"/>'
        '<ellipse class="ik" cx="0" cy="13" rx="3" ry="4"/>' + _CHEEKS
    ),
    "grumpy": (
        '<circle class="ik" cx="-13" cy="2" r="3.5"/><circle class="ik" cx="13" cy="2" r="3.5"/>'
        '<path class="ln" d="M-20 -7L-7 -3"/><path class="ln" d="M20 -7L7 -3"/>'
        '<path class="ln" d="M-7 16Q0 9 7 16"/>'
    ),
    "happy": (
        '<path class="ln" d="M-19 2Q-13 -7 -7 2"/><path class="ln" d="M7 2Q13 -7 19 2"/>'
        '<path class="ik" d="M-8 10Q0 25 8 10Z"/>' + _CHEEKS
    ),
    "curious": (
        _eye(-13, 6, 2) + _eye(13, 6, 2)
        + '<path class="ln" d="M-20 -11Q-13 -15 -6 -11"/><path class="ln" d="M7 -15Q13 -20 20 -14"/>'
        '<ellipse class="ik" cx="3" cy="14" rx="3" ry="3.5"/>'
    ),
    "derpy": (
        _eye(-13, 7, 2) + _eye(13, 4, 1)
        + '<path class="ln" d="M-8 13Q0 19 8 11"/>'
        '<path class="ac" d="M2 14L2 22Q6 26 10 22L9 12Z"/>'
    ),
    "royal": (
        '<circle class="ik" cx="-13" cy="1" r="3.5"/><circle class="ik" cx="13" cy="1" r="3.5"/>'
        '<path class="ln" d="M-21 -7Q-13 -11 -6 -7"/><path class="ln" d="M6 -7Q13 -11 21 -7"/>'
        '<path class="ln" d="M-7 11Q0 17 7 11"/>' + _CHEEKS
    ),
    "wizard": (
        _eye(-13, 4.5) + _eye(13, 4.5)
        + '<path class="ln" d="M-6 11Q0 17 6 11"/>'
    ),
    "cozy": (
        '<path class="ln" d="M-19 2Q-13 -4 -7 2"/><path class="ln" d="M7 2Q13 -4 19 2"/>'
        '<path class="ln" d="M-6 11Q0 17 6 11"/>'
        '<ellipse class="ch" cx="-22" cy="11" rx="6.5" ry="4.5"/><ellipse class="ch" cx="22" cy="11" rx="6.5" ry="4.5"/>'
    ),
    "cosmic": (
        '<path class="ik" d="M-13 -8L-10.5 -2.5L-5 0L-10.5 2.5L-13 8L-15.5 2.5L-21 0L-15.5 -2.5Z"/>'
        '<path class="ik" d="M13 -8L15.5 -2.5L21 0L15.5 2.5L13 8L10.5 2.5L5 0L10.5 -2.5Z"/>'
        '<path class="ik" d="M-7 10Q0 22 7 10Z"/>' + _CHEEKS
    ),
}
