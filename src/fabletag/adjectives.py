"""Adjectives map to a face expression and an optional accessory."""

from typing import NamedTuple


class Mood(NamedTuple):
    face: str  # key in faces.FACES
    accessory: str | None = None  # key in accessories.ACCESSORIES


ADJECTIVES: dict[str, Mood] = {
    "sleepy": Mood("sleepy", "nightcap"),
    "grumpy": Mood("grumpy"),
    "happy": Mood("happy"),
    "curious": Mood("curious"),
    "derpy": Mood("derpy"),
    "royal": Mood("royal", "crown"),
    "wizard": Mood("wizard", "wizard_hat"),
    "cozy": Mood("cozy", "beanie"),
    "cosmic": Mood("cosmic", "stars"),
}
