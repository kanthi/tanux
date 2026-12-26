"""Dolphin documents, device illustrations and category colors."""

from art import bead, g, l, lift, o, p, r, rot, sq


def documents():
    # Marks occupy a common 24-unit field on the lower half of the paper.
    return {
        "application-javascript": (
            "gold",
            l(
                "M9 5V15Q9 22 3 18M21 6C14 2 10 11 17 12S20 23 13 18",
                "currentColor",
                2.8,
            ),
        ),
        "application-json": (
            "peach",
            l(
                "M9 3Q5 3 6 8Q6 12 2 12Q6 12 6 16Q5 21 9 21M15 3Q19 3 18 8Q18 12 22 12Q18 12 18 16Q19 21 15 21",
                "currentColor",
                2.4,
            ),
        ),
        "text-x-python": (
            "ocean",
            p("M7 8V5Q7 2 12 2T17 5V9Q17 12 13 12H9Q5 12 5 16Q0 16 2 9Q3 8 7 8Z")
            + p(
                "M17 16V19Q17 22 12 22T7 19V16Q7 13 11 13H15Q19 13 19 8Q24 8 22 15Q21 16 17 16Z",
                "gold",
            )
            + o(10, 5, 1, "#2168b9")
            + o(14, 19, 1, "#805a11"),
        ),
        "text-x-cmake": (
            "red",
            p("M3 20L12 3L11 15Z M13 4L22 20L13 15Z M5 21L12 16L20 21Z"),
        ),
        "text-css": (
            "purple",
            l("M10 3L6 21M18 3L14 21M4 9H21M3 15H20", "currentColor", 2.4),
        ),
        "text-html": (
            "copper",
            l("M9 5L2 12L9 19M15 5L22 12L15 19", "currentColor", 2.7),
        ),
        "text-x-source": ("indigo", None),
        "text-x-generic": (
            "gray",
            l("M3 5H21M3 10H21M3 15H21M3 20H14", "currentColor", 2.2),
        ),
        "text-x-generic-template": (
            "lake",
            r(3, 4, 18, 16, 1, "none", "currentColor", 2)
            + l("M3 10H21M10 10V20", "currentColor", 2),
        ),
        "text-x-script": ("steel", l("M4 6L10 12L4 18M12 18H20", "#86ff94", 2.6)),
        "application-pdf": (
            "ruby",
            l(
                "M3 20C11 15 16 1 11 3C6 6 20 21 21 15C22 10 0 15 3 20Z",
                "currentColor",
                1.8,
            ),
        ),
        "application-x-executable": ("ink", p("M6 3L21 12L6 21Z")),
        "application-x-desktop": ("lake", None),
        "application-epub+zip": ("leather", None),
        "application-pgp-encrypted": ("jade", None),
        "application-pgp-keys": ("gold", None),
        "application-x-bittorrent": ("purple", None),
        "application-x-cd-image": ("steel", None),
        "application-x-rpm": ("ocean", None),
        "application-x-sqlite3": ("mint", None),
        "audio-x-generic": ("pink", None),
        "audio-x-mpegurl": ("rose", None),
        "font-x-generic": ("ink", None),
        "image-svg+xml": (
            "peach",
            l("M3 20Q3 5 20 5M3 5H20", "currentColor", 2)
            + r(1, 17, 5, 5, 1, "currentColor")
            + r(17, 2, 5, 5, 1, "currentColor")
            + o(3, 5, 2, "currentColor"),
        ),
        "image-x-generic": ("purple", None),
        "message-rfc822": ("blue", None),
        "package-x-generic": ("leather", None),
        "unknown": ("gray", None),
        "video-x-generic": ("indigo", None),
        "x-office-address-book": ("leather", None),
        "x-office-calendar": ("red", None),
        "x-office-document": ("ocean", l("M3 5H21M3 11H21M3 17H15", "currentColor", 3)),
        "x-office-drawing": ("gold", None),
        "x-office-presentation": ("peach", None),
        "x-office-spreadsheet": (
            "jade",
            r(3, 4, 18, 16, 1, "none", "currentColor", 2)
            + l("M3 9H21M3 14H21M9 4V20M15 4V20", "currentColor", 2),
        ),
    }


def file_art(name, symbol, dark):
    mat, mark = documents()[name]
    paper = "M16 16Q16 6 26 6H59L84 31V84Q84 94 74 94H26Q16 94 16 84Z"
    body = p(paper, "ink" if dark else "glass", "#8a91a6", 1.2)
    body += l("M27 20H47M27 27H40", "#9ea5ba", 2.6)
    body += lift("M59 6V23Q59 31 67 31H84Z", mat, 0.6)
    body += lift(sq(20, 36, 60, 54), mat, 0.6)
    ink = "#453314" if mat == "gold" else "#fff"
    body += g(
        (mark or symbol)
        .replace("currentColor", ink)
        .replace('opacity="0.33"', 'opacity=".5"'),
        "translate(26 39) scale(2)",
    )
    return body


def hardware():
    """Distinct silhouettes keep attached devices recognizable in file lists."""
    h = {}

    def add(name, body, mat="tin"):
        h[name] = (mat, body)

    add(
        "audio-card",
        lift(sq(12, 25, 76, 50), "jade")
        + r(23, 75, 38, 5, 1, "gold")
        + r(21, 37, 28, 26, 4, "ink")
        + "".join(
            bead(69, y, 5, c) for y, c in [(36, "pink"), (50, "leaf"), (64, "aqua")]
        ),
    )
    add(
        "audio-headphones",
        l("M20 58V48A30 30 0 0 1 80 48V58", "steel", 9)
        + l("M20 43A30 30 0 0 1 80 43", "rim", 2)
        + "".join(
            lift(sq(x, 45, 22, 34), "iron") + r(x + 7, 48, 8, 28, 4, "coal")
            for x in (12, 66)
        ),
        "gold",
    )
    add(
        "audio-input-microphone",
        l("M27 46A23 23 0 0 0 73 46M50 69V82M37 82H63", "iron", 6)
        + lift(sq(35, 14, 30, 44), "metal")
        + l("M36 29H44M36 36H44M56 29H64M56 36H64", "#626271", 3),
        "lake",
    )
    add(
        "audio-speakers",
        lift(sq(22, 12, 56, 76), "steel")
        + bead(50, 31, 10, "iron")
        + bead(50, 60, 19, "grip")
        + bead(50, 60, 10, "gold"),
    )
    add(
        "battery",
        r(42, 10, 16, 10, 3, "chrome")
        + lift(sq(27, 17, 46, 69), "iron")
        + r(31, 33, 38, 49, 7, "leaf")
        + p("M54 39L39 60H49L45 74L62 52H52Z", "snow"),
    )
    add("bluetooth", l("M32 33L66 65L46 82V18L66 35L32 67", "glass", 7), "ocean")
    add(
        "camera-video",
        p("M63 45L87 30V70L63 55Z", "iron")
        + lift(sq(12, 26, 55, 48), "steel")
        + bead(26, 39, 5, "ruby"),
    )
    add(
        "camera-web",
        r(31, 74, 38, 7, 3, "steel")
        + bead(50, 45, 30, "iron")
        + bead(50, 45, 22, "coal")
        + bead(50, 45, 14, "lens")
        + o(45, 40, 3, "snow"),
    )
    display = (
        lift(sq(13, 19, 74, 50), "iron")
        + r(17, 23, 66, 42, 6, "ocean")
        + p("M17 55Q29 39 50 52T83 40V59Q83 65 77 65H23Q17 65 17 59Z", "aqua")
    )
    add(
        "computer",
        r(44, 62, 12, 17, 2, "foil") + r(32, 77, 36, 5, 2, "metal") + display,
    )
    add(
        "computer-laptop",
        display
        + lift("M13 68H87L92 73Q92 78 85 78H15Q8 78 8 73Z", "metal")
        + l("M41 71H59", "iron", 2),
    )
    pins = "".join(
        rot(l("M33 16V27M44 16V27M56 16V27M67 16V27", "gold", 5), a)
        for a in range(0, 360, 90)
    )
    add(
        "cpu",
        pins
        + lift(sq(21, 21, 58, 58), "steel")
        + r(30, 30, 40, 40, 6, "foil", "rim")
        + o(36, 36, 2, "gray"),
        "mint",
    )
    add(
        "drive-harddisk",
        lift("M25 22H75L88 59V75H12V59Z", "metal")
        + r(13, 55, 74, 20, 5, "iron")
        + r(19, 62, 41, 5, 2, "key")
        + bead(76, 65, 3, "leaf"),
    )
    add(
        "drive-harddisk-solidstate",
        lift(sq(23, 15, 54, 70), "ink")
        + r(30, 22, 40, 39, 5, "aqua")
        + "".join(r(x, 69, 4, 8, 1, "gold") for x in range(33, 68, 6)),
    )
    add(
        "drive-removable-media-usb",
        r(34, 13, 32, 28, 2, "metal", "rim")
        + r(39, 19, 7, 9, 1, "iron")
        + r(54, 19, 7, 9, 1, "iron")
        + lift(sq(27, 36, 46, 51), "ocean")
        + bead(50, 73, 5, "leaf"),
    )
    add(
        "input-joystick",
        lift(
            "M12 65L18 37Q22 23 39 30H61Q78 23 82 37L88 65Q89 87 65 63H35Q11 87 12 65Z",
            "glass",
        )
        + l("M24 45H40M32 37V53", "ink", 5)
        + bead(63, 49, 5, "ruby")
        + bead(74, 40, 5, "jade"),
        "purple",
    )
    add(
        "input-keyboard",
        lift(sq(9, 25, 82, 50), "iron")
        + "".join(
            r(x, y, 8, 8, 2, "glass") for x in range(16, 85, 10) for y in (31, 42, 53)
        )
        + r(30, 64, 40, 6, 2, "glass"),
    )
    add(
        "input-mouse",
        lift(sq(25, 12, 50, 76), "snow")
        + l("M50 13V45M26 45H74", "#999fb2", 1.6)
        + r(46, 21, 8, 16, 4, "iron"),
        "lake",
    )
    add(
        "input-tablet",
        lift(sq(19, 13, 62, 74), "steel")
        + r(24, 18, 52, 62, 6, "indigo")
        + l("M42 76H58", "#fff", 2),
    )
    add(
        "input-tablet-stylus",
        rot(
            lift("M44 16Q50 10 56 16V73L50 90L44 73Z", "metal")
            + r(44, 24, 12, 5, 1, "iron")
            + p("M47 81H53L50 90Z", "ink"),
            39,
        ),
        "lake",
    )
    add(
        "media-flash-sd-mmc",
        lift("M23 32L41 14H77V86H23Z", "steel")
        + "".join(r(x, 18, 5, 15, 1, "gold") for x in range(42, 74, 8))
        + r(28, 39, 44, 37, 5, "ruby"),
    )
    add(
        "media-floppy",
        lift("M17 16H72L84 28V84H17Z", "ocean")
        + r(33, 16, 35, 25, 2, "metal")
        + r(52, 19, 9, 19, 1, "ink")
        + r(26, 50, 48, 34, 2, "paper")
        + l("M32 58H66M32 65H62", "#9399aa", 2),
    )
    add(
        "media-optical",
        bead(50, 50, 37, "disc")
        + rot(o(50, 50, 36, "rainbow"), 35)
        + bead(50, 50, 12, "foil")
        + o(50, 50, 7, "coal"),
        "ink",
    )
    add(
        "network-router",
        l("M25 56V23M75 56V23", "iron", 5)
        + lift(sq(12, 46, 76, 29), "glass")
        + "".join(bead(x, 61, 3, "jade") for x in [24, 34, 44])
        + r(58, 57, 20, 8, 2, "key"),
        "lake",
    )
    add(
        "network-server",
        "".join(
            lift(sq(19, y, 62, 21), "steel")
            + bead(31, y + 10, 3, "leaf")
            + r(43, y + 8, 28, 4, 2, "iron")
            for y in [16, 39, 62]
        ),
    )
    add(
        "network-wired",
        r(37, 14, 26, 16, 3, "metal")
        + lift(sq(19, 25, 62, 48), "ink")
        + r(26, 33, 48, 26, 3, "coal")
        + r(41, 57, 18, 9, 1, "coal")
        + "".join(r(x, 36, 3, 9, 1, "gold") for x in range(31, 71, 5)),
    )
    add(
        "network-wireless",
        l("M15 37Q50 6 85 37M26 50Q50 29 74 50M38 63Q50 52 62 63", "glass", 8)
        + bead(50, 76, 6, "snow"),
        "blue",
    )
    add(
        "phone",
        lift(sq(28, 12, 44, 76), "coal")
        + r(32, 16, 36, 68, 8, "aqua")
        + r(42, 18, 16, 4, 2, "coal")
        + l("M42 79H58", "#fff", 2),
    )
    add(
        "printer",
        r(26, 15, 48, 35, 2, "glass")
        + lift(sq(12, 34, 76, 37), "ink")
        + bead(75, 44, 3, "leaf")
        + r(21, 54, 58, 9, 2, "coal")
        + r(27, 58, 46, 25, 1, "paper")
        + l("M33 66H64M33 73H56", "#8b8391", 2),
    )
    add(
        "projector",
        lift(sq(13, 30, 74, 40), "glass")
        + l("M21 46H37M21 53H37", "iron", 3)
        + bead(63, 50, 17, "iron")
        + bead(63, 50, 12, "lens")
        + o(60, 45, 2, "snow"),
        "lake",
    )
    return h
