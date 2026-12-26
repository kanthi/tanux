"""Shared names and grayscale material values for CX Splash and CX Frost."""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Variant:
    dark: bool
    mono: bool
    collection: str = "Splash"

    @property
    def mode(self):
        return "Dark" if self.dark else "Light"

    @property
    def launcher(self):
        return "cx-" + self.collection.lower()

    @property
    def family(self):
        return self.launcher + ("-mono" if self.mono else "")

    @property
    def icon(self):
        return self.family + ("-dark" if self.dark else "")

    @property
    def title(self):
        return (
            f"CX {self.collection} " + ("Monochrome " if self.mono else "") + self.mode
        )

    @property
    def scheme(self):
        return "CX" + self.collection + ("Mono" if self.mono else "") + self.mode

    @property
    def theme(self):
        return self.family + "-" + self.mode.lower()


VARIANTS = [Variant(dark, mono) for mono in (False, True) for dark in (False, True)]

# Map material roles independently. Yellow paper, green foliage and blue water
# need different tonal ranges even when the original colors have similar luma.
TONES = {
    "red": "a4 64 39 68",
    "ruby": "dc 94 56 84",
    "green": "dd 99 61 88",
    "blue": "c0 82 4b 85",
    "ocean": "a8 72 38 1a",
    "jade": "96 60 29 42",
    "lake": "ec bd 8a b0",
    "purple": "bf 86 4d 7a",
    "pink": "d7 83 36 71",
    "gold": "fa de 99 c8",
    "peach": "ea ab 66 91",
    "leaf": "b9 80 41 6d",
    "mint": "c9 88 43 79",
    "aqua": "eb af 73",
    "rose": "de 96 55 2f",
    "petal": "fb c0 89 47 28",
    "lens": "eb 86 2e 08 43",
    "stamp": "70 c8 9b 36",
    "apple": "ff f5 ce",
    "shell": "ff ee cd",
    "lilac": "fa cc 91 be",
    "grape": "85 49 22 45",
    "night": "4b 25 12 32",
    "sunset": "ff cd 7c 45",
    "scope": "41 1b 05",
    "crt": "49 29 0f 02",
}


def neutral(hexcode):
    if len(hexcode) == 3:
        hexcode = "".join(c + c for c in hexcode)
    red, green, blue = bytes.fromhex(hexcode)
    value = round(0.25 * red + 0.65 * green + 0.10 * blue)
    return f"{value:02x}" * 3


def monochrome(svg):
    # Match literal colors only. A URL or an element ID can also start with #.
    return re.sub(
        r'(?<=[":])#([a-fA-F0-9]{6}|[a-fA-F0-9]{3})(?=[";])',
        lambda m: "#" + neutral(m[1]),
        svg,
    )
