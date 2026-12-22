"""Color palettes. Add an entry to PALETTES to add a new color/vibe word.

Keys per variant:
  bg      background fill          pat     subtle background pattern color
  body    main body fill           body2   secondary fill (shading, caps)
  ink     outlines                 feat    facial features (must contrast with body)
  cheek   blush                    accent  accessory fill
"""

_KEYS = ("bg", "body", "body2", "ink", "feat", "cheek", "accent", "pat")


def _v(*values: str) -> dict[str, str]:
    return dict(zip(_KEYS, values))


PALETTES: dict[str, dict[str, dict[str, str]]] = {
    "moss": {
        "light": _v("#e6f0dc", "#9fd18b", "#7bb872", "#2f3b2c", "#2f3b2c", "#f4a6a6", "#f6d365", "#cfe3bf"),
        "dark": _v("#1f2a22", "#a8d5a0", "#86bd86", "#d5efc9", "#22301f", "#e58f9a", "#f2d27a", "#2a382d"),
    },
    "peach": {
        "light": _v("#fff0e4", "#ffc9a8", "#f7a98a", "#4a2f2b", "#4a2f2b", "#ff9aa8", "#ffe08a", "#ffdcc4"),
        "dark": _v("#2c2220", "#f6c3a6", "#e5a58c", "#ffe3d3", "#40272a", "#ee8f9c", "#f5d98b", "#3a2c29"),
    },
    "berry": {
        "light": _v("#f6e3f0", "#d98bc0", "#bd6aa5", "#3d2340", "#3d2340", "#ffa3b8", "#ffe17d", "#ecc7e1"),
        "dark": _v("#271a2b", "#d9a0cc", "#bf80b2", "#f6d9f0", "#3a1f3d", "#f08aa6", "#f3dc84", "#352338"),
    },
    "sky": {
        "light": _v("#e0f0fb", "#9fd0f2", "#78b4e3", "#23334a", "#23334a", "#ffb0b8", "#ffe08a", "#c4e0f5"),
        "dark": _v("#1a2431", "#a5cdee", "#86b2dc", "#d8ecfb", "#1f2f45", "#ee93a4", "#f4dc8c", "#243245"),
    },
    "honey": {
        "light": _v("#fdf3d3", "#f7d36a", "#eab94a", "#4a3718", "#4a3718", "#ff9f91", "#b78be0", "#f6e5a8"),
        "dark": _v("#2b2518", "#f1d68a", "#dbb968", "#fff0c4", "#463414", "#eb967f", "#b9a0e6", "#393120"),
    },
    "lilac": {
        "light": _v("#ece6f9", "#c3b1ee", "#a692dd", "#2f2748", "#2f2748", "#ffa9c0", "#ffe38e", "#dcd2f3"),
        "dark": _v("#201d2e", "#c4b6ea", "#a898d6", "#e9e2fb", "#2d2547", "#ec94b0", "#f2dd8e", "#2c2840"),
    },
    "mint": {
        "light": _v("#dff5ee", "#92dcc4", "#6cc5aa", "#1f3a34", "#1f3a34", "#ffa8a8", "#ffd77a", "#c3ebdf"),
        "dark": _v("#18292a", "#9adbc6", "#7bc2ac", "#d2f5ea", "#1b3a35", "#ea9395", "#f2d88a", "#223a3a"),
    },
    "coral": {
        "light": _v("#ffe5e1", "#ff9f94", "#ee7f76", "#4a2523", "#4a2523", "#ffc2c9", "#ffe28a", "#ffcdc6"),
        "dark": _v("#2d1f20", "#f3a198", "#de8279", "#ffd9d3", "#4a2524", "#f09aa6", "#f4dc8e", "#3b2a2b"),
    },
}
