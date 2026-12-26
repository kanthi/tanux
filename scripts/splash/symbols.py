"""Small pixel-grid marks. Keep color roles and opacity independent of the palette."""

from art import g, l, o, p, r
from variants import monochrome

INK = "currentColor"


def battery(name):
    state = name.removeprefix("battery-").removesuffix("-charging")
    levels = {
        "empty": 0,
        "caution": 10,
        "low": 20,
        "good": 70,
        "full": 100,
        "full-charged": 100,
    }
    level = int(state[6:]) if state.startswith("level-") else levels[state]
    charging = name.endswith("-charging")
    # Keep the bolt outside the meter, so it never hides the fill at low charge.
    x = 8 if charging else 1.5
    w = 12 if charging else 18
    case = r(x, 6, w, 12, 2, "none", INK, 1.9) + l("M22 10V14", INK, 1.8)
    if level:
        case += r(x + 2.1, 8.2, round((w - 4.2) * level / 100, 2), 7.6, 0.65, INK)
    if charging:
        case += p("M6.4 3L.5 13H3.5L1.9 21L7.1 10.7H4.4Z", INK)
    return case


def mark(cat, name):
    if cat == "status":
        if name.startswith("battery-"):
            return battery(name)
        if name == "network-vpn":
            return (
                g(p("M12 2L21 5Q21 18 12 22Q3 18 3 5Z"), "", 0.36)
                + o(12, 10, 3, INK)
                + l("M12 11V16", INK, 2.6)
            )
        if name == "display-brightness":
            return (
                g(o(12, 12, 6, INK), "", 0.38)
                + p("M12 6A6 6 0 0 0 12 18Z")
                + l(
                    "M12 1V3M12 21V23M1 12H3M21 12H23M4 4L5.5 5.5M18.5 18.5L20 20M4 20L5.5 18.5M18.5 5.5L20 4",
                    INK,
                    2,
                )
            )
    if cat == "apps":
        if name == "system-file-manager":
            return g(r(10.5, 1, 3, 22, 1, INK), "", 0.55) + p(
                "M5 4H21V10H5L1 7ZM3 13H19L23 16L19 19H3Z"
            )
        if name == "multimedia-player":
            return (
                g(o(12, 12, 10, INK), "", 0.36)
                + o(12, 12, 3, INK)
                + r(16, 9, 7, 6, 1.8, INK)
            )
        if name == "accessories-text-editor":
            return l("M7 6L2 12L7 18M17 6L22 12L17 18M14 3L10 21", INK, 2.4)
        if name == "internet-chat":
            return (
                g(
                    p("M12 2Q22 2 22 11Q22 15 19 18L21 22L15 20Q2 22 2 11Q2 2 12 2Z"),
                    "",
                    0.36,
                )
                + o(9, 9, 1.25, INK)
                + o(15, 9, 1.25, INK)
                + l("M7 13Q12 18 17 13", INK, 2)
            )
        if name == "knotes":
            return (
                g(r(2, 3, 17, 18, 3, INK), "", 0.36)
                + l("M6 9H12M6 13H9", INK, 2)
                + p("M10 21L11 17L20 6L23 9L14 20Z")
            )
        if name == "office-calendar":
            return (
                g(r(2, 4, 20, 18, 4, INK), "", 0.36)
                + l("M7 2V6M12 2V6M17 2V6", INK, 2.3)
                + "".join(
                    o(x, y, 1.95 if x == 12 and y == 16 else 1.4, INK)
                    for x in (7, 12, 17)
                    for y in (11, 16)
                )
            )
    return None


def render(src, cat, size, variant):
    fg = (
        ("#f5f5f5" if variant.dark else "#202020")
        if variant.mono
        else ("#f8f1ff" if variant.dark else "#382a41")
    )
    original = "#edf2fb" if variant.dark else "#242934"
    result = src.read_text().replace(original, fg)
    body = mark(cat, src.stem.removesuffix("-symbolic"))
    if body:
        start = result.index(">", result.index('<g class="ColorScheme-Text"')) + 1
        result = result[:start] + body + result[result.rindex("</g>") :]
    else:
        result = result.replace('opacity="0.33"', 'opacity="0.36"').replace(
            'stroke-width="2.15"',
            'stroke-width="2.2"' if size == "16x16" else 'stroke-width="2"',
        )
    return monochrome(result) if variant.mono else result
