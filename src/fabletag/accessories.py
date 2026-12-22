"""Accessories, drawn around (0, 0) where the origin rests on top of the body.

Classes: ac = accent fill + outline, ik = feature fill.
"""

_SPARKLE = "M0 -8L2.5 -2.5L8 0L2.5 2.5L0 8L-2.5 2.5L-8 0L-2.5 -2.5Z"

ACCESSORIES: dict[str, str] = {
    "crown": (
        '<path class="ac" d="M-19 4L-23 -20L-10 -10L0 -24L10 -10L23 -20L19 4Z"/>'
        '<circle class="ik" cx="0" cy="-5" r="2.5"/>'
    ),
    "wizard_hat": (
        '<path class="ac" d="M-17 2L-2 -34Q2 -38 6 -33L17 2Z"/>'
        '<ellipse class="ac" cx="0" cy="3" rx="30" ry="7"/>'
        f'<path class="ik" transform="translate(1 -13) scale(0.8)" d="{_SPARKLE}"/>'
    ),
    "nightcap": (
        '<path class="ac" d="M-24 4Q-26 -22 6 -24Q28 -24 34 -6Q36 0 30 4Z"/>'
        '<circle class="ac" cx="34" cy="-6" r="6"/>'
    ),
    "beanie": (
        '<path class="ac" d="M-24 2Q-24 -24 0 -24Q24 -24 24 2Z"/>'
        '<rect class="b2" x="-27" y="-4" width="54" height="10" rx="5"/>'
        '<circle class="ac" cx="0" cy="-27" r="6"/>'
    ),
    "stars": (
        f'<path class="ac" transform="translate(-34 -4) scale(1.1)" d="{_SPARKLE}"/>'
        f'<path class="ac" transform="translate(36 -8) scale(1.3)" d="{_SPARKLE}"/>'
        f'<path class="ac" transform="translate(4 -18) scale(0.9)" d="{_SPARKLE}"/>'
    ),
}
