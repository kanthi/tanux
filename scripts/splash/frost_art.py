"""CX Frost glass surfaces and application marks on a 100-unit grid."""

import re
from functools import cache
from math import cos, pi, sin

from art import g, gradient, l, o, p, r, rot, scale, shift
from variants import monochrome

# Foreground glass colors, independent of the translucent tile.
HUES = {
    "blue": "98eaff 3885fc 1647cc",
    "aqua": "a5ffff 21ccec 057198",
    "violet": "efbaff b454fa 6126ce",
    "rose": "ffb6da ff4f94 be1567",
    "red": "ffad86 ff443d b82415",
    "amber": "fff1a3 ffb32d c66a07",
    "gold": "ffffbd f5d047 b07c04",
    "mint": "b9ffdc 3fe785 09934d",
    "ice": "ffffff e2edff 929bac",
}
# Purposefully separated values make overlapping panels legible without hue.
GRAY = {
    "blue": "c9 72 31",
    "aqua": "fa b7 6c",
    "violet": "bf 79 49",
    "rose": "f0 8e 4f",
    "red": "ab 60 28",
    "amber": "ef a5 65",
    "gold": "ff e1 9d",
    "mint": "f8 a4 57",
    "ice": "ff e8 94",
}
SHELL = "M30 3H70C89 3 97 11 97 30V70C97 89 89 97 70 97H30C11 97 3 89 3 70V30C3 11 11 3 30 3Z"
DIAG = 'x1=".12" y1=".06" x2=".87" y2=".96"'


@cache
def materials(v, accent):
    dark = v.dark
    if v.mono:
        accent = "ice"
    tint = HUES[accent].split()[1]
    light = tint if accent != "ice" else "ffffff"
    defs = {}

    def linear(name, colors, direction=DIAG):
        defs[name] = gradient(name, colors, direction)

    def radial(name, colors, x=0.5, y=0.5, radius=0.5):
        defs[name] = gradient(name, colors, f'cx="{x}" cy="{y}" r="{radius}"', True)

    linear(
        "glass",
        "ffffffb0 ffffff56 ffffff26 ffffff12"
        if dark
        else "ffffffec ffffff9a ffffff43 dae0f033",
    )
    linear(
        "milk",
        "ffffff ffffffed f0f1f7b8 d8dce37f"
        if dark
        else "ffffff ffffffea f8faffb4 e1e5ef8b",
    )
    linear(
        "ink",
        "ffffff f9fafb ebeef3bf a8afbaab" if dark else "8d93a3 51576b 343847 232530",
    )
    linear("deep", "737985 30333c 14161b 22252e")
    linear("steel", "ffffff 666976 272937 adafba e9edf5")
    radial("aura", f"{light}83 {light}49 {light}20 {light}00", 0.5, 0.5, 0.46)
    radial(
        "sheet",
        "ffffffeb dbdce1b5 989da9a8 474952a6"
        if dark
        else "dadde7f0 9296a8f2 666b80f7 303443",
        0.23,
        0.07,
        1.04,
    )
    for name, colors in HUES.items():
        if v.mono:
            colors = " ".join(t * 3 for t in GRAY[name].split())
        a, b, c = colors.split()
        linear(name, f"{a} {b}f7 {c}eb")
        radial(name + "Light", f"{b}bf {b}55 {b}19 {b}00")
    return defs


def svg(name, accent, body, v, tile=True):
    data = ""
    if tile:
        clear = accent == "ice" or v.mono
        # Keep the whole perimeter at one opacity. The tint ends inside it.
        data = g(p(SHELL, "#121523" if v.dark else "#b4bcd0"), "", 0.60)
        data += g(p(SHELL, "aura"), "", 0.11 if clear else 0.53)
    data += body
    required = set(re.findall(r"url\(#([^)]+)\)", data))
    paints = materials(v, accent)
    defs = "\n".join(paints[key] for key in sorted(required))
    result = f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 100 100" stroke-linejoin="round" stroke-linecap="round">\n<title>{name}</title>\n<defs>\n{defs}\n</defs>\n{data}\n</svg>\n'
    return monochrome(result) if v.mono else result


def launcher(name, hue, body, v):
    # Match the optical dock footprint in scripts/standardize-icon-sizes.py.
    image = svg(name, hue, body, v)
    if name.startswith("start-here"):
        return image
    return image.replace(
        'viewBox="0 0 100 100"', 'viewBox="-6.729 -6.729 113.457 113.457"'
    )


def pane(d, paint="glass"):
    return p(d, paint)


def disk(x, y, rad, paint="glass"):
    return o(x, y, rad, paint)


def panel(x, y, w, h, rad, paint="glass"):
    return r(x, y, w, h, rad, paint)


def halo(x, y, rad, hue="ice", power=0.65):
    return g(o(x, y, rad, hue + "Light"), "", power)


def ring(x, y, rad, w=5, paint="glass"):
    return o(x, y, rad, "none", paint, w)


def folder(mark="", tone="sheet"):
    back = pane("M17 68V29Q17 22 24 22H37Q40 22 44 26Q47 29 51 29H76Q83 29 83 36V68Z")
    return (
        back
        + panel(20, 34, 60, 37, 5, "milk")
        + halo(42, 44, 33, "ice", 0.6)
        + panel(17, 39, 66, 40, 7, tone)
        + mark
    )


def cog():
    sector = ""
    for i in range(8):
        for angle, rad in [(-19, 26), (-13, 27), (-8, 33), (8, 33), (13, 27), (19, 26)]:
            a = (i * 45 + angle) * pi / 180
            sector += f"{50 + rad * cos(a):.2f} {50 + rad * sin(a):.2f} "
    return pane("M" + sector + "Z M50 33A17 17 0 1 0 50 67A17 17 0 1 0 50 33Z") + disk(
        50, 50, 10, "ink"
    )


def compass(dark=False):
    return (
        ring(50, 50, 30, 4.5)
        + "".join(rot(pane("M46 45L50 24L54 45Z", "milk"), i * 90) for i in range(4))
        + halo(49, 51, 23)
        + pane("M26 76L42 42L74 24L58 58Z", "milk" if dark else "steel")
        + disk(50, 50, 4.6, "deep")
    )


def petals(mono):
    petals = ""
    for i, c in enumerate(
        ("milk", "amber", "glass", "aqua", "milk", "violet", "glass", "red")
    ):
        if mono:
            c = ("glass", "ink", "milk", "sheet")[i % 4]
        piece = panel(43, 19, 16, 30, 8, c)
        if c in HUES:
            piece = halo(51, 36, 23, c, 0.75) + piece
        petals += rot(piece, i * 45)
    return petals


def camera(dark=False):
    return (
        pane(
            "M17 43Q17 35 25 35H33Q36 35 39 30Q41 26 46 26H55Q60 26 62 30Q65 35 68 35H75Q83 35 83 43V68Q83 76 75 76H25Q17 76 17 68Z"
        )
        + ring(50, 54, 13, 5.5, "ink")
        + disk(50, 54, 9, "deep" if dark else "milk")
        + disk(73, 42, 2.7, "ink")
    )


def calendar(tint):
    return (
        panel(20, 25, 60, 54, 10)
        + r(30, 17, 5, 13, 2.5, "glass")
        + r(65, 17, 5, 13, 2.5, "glass")
        + pane("M20 40V35Q20 25 30 25H70Q80 25 80 35V40Z", tint)
        + "".join(
            disk(32 + 12 * (i % 4), 49 + 10 * (i // 4), 3.3 if i == 6 else 2.6, "ink")
            for i in range(1, 11)
        )
    )


def notes(tone):
    return pane(
        "M20 68L22 56L60 18Q64 14 68 18L73 23Q76 26 72 30L34 68L18 72Z", tone
    ) + panel(17, 76, 66, 6, 3)


def feather(tone):
    return (
        pane("M16 80C25 29 71 54 84 16C82 66 37 44 16 80Z", tone)
        + pane("M16 80C32 48 66 67 83 28C74 73 40 51 16 80Z", "milk")
        + pane("M16 80C31 60 51 74 71 52C57 73 34 65 16 80Z", "ink")
    )


def album():
    return (
        disk(50, 50, 33)
        + ring(50, 50, 21, 5, "ink")
        + pane("M44 40Q44 37 47 39L61 48Q64 50 61 52L47 61Q44 63 44 60Z", "ink")
    )


def applications(v):
    a = {}
    inset = "deep" if v.dark and v.mono else "milk"

    def add(names, hue, body):
        for name in names.split():
            a[name] = hue, body

    def tint(hue):
        return "ink" if v.mono else hue

    grid = "".join(
        panel(x, y, 13, 13, 4, "ink" if x == y or x + y == 87 else "glass")
        for x in (24, 43.5, 63)
        for y in (24, 43.5, 63)
    )
    add("cx-frost cx-splash cx-simple cx-skeu start-here-kde-plasma", "ice", grid)
    add("system-file-manager", "ice", folder())
    add("systemsettings", "ice", cog())
    add("internet-web-browser org.kde.konqueror", "ice", compass(v.dark))
    add("preferences-desktop-wallpaper", "ice", petals(v.mono))
    add("camera-photo", "ice", camera(v.dark))
    add("office-calendar", "red", calendar("milk" if v.mono else "red"))
    add("multimedia-player audio-player youtube-music", "ice", album())
    add("accessories-paint", "violet", feather(tint("violet")))
    add("knotes", "amber", notes(tint("amber")))
    add(
        "accessories-dictionary",
        "red",
        pane("M19 27Q34 23 50 31V80Q34 72 19 76Z", "milk")
        + pane(
            "M50 31Q64 22 81 25V74Q64 71 50 80Z",
            "glass" if v.dark and v.mono else tint("red"),
        ),
    )
    add(
        "internet-mail",
        "ice",
        panel(16, 29, 68, 46, 7)
        + pane("M19 72L46 49Q50 46 54 49L81 72Q79 75 75 75H25Q21 75 19 72Z", "glass")
        + halo(47, 49, 36)
        + pane(
            "M16 34Q16 26 25 26H75Q84 26 84 34L54 56Q50 59 46 56Z",
            "milk" if v.dark else "ink",
        ),
    )
    add(
        "org.kde.kweather",
        "amber",
        disk(38, 39, 14, tint("amber"))
        + halo(41, 43, 19, "amber")
        + pane("M34 73A15 15 0 1 1 38 44A22 22 0 1 1 61 73Z", "milk"),
    )
    add(
        "spotify",
        "mint",
        disk(50, 50, 30)
        + l(
            "M34 43Q49 36 67 43M37 52Q51 46 64 52M41 61Q51 57 61 61", tint("mint"), 5.6
        ),
    )
    add(
        "clock",
        "aqua",
        disk(50, 50, 32)
        + "".join(
            rot(l("M50 21V24", "#ffffff" if v.dark else "#717887", 1.65), a)
            for a in range(0, 360, 30)
        )
        + l("M36 40L50 50L69 36", "ink", 3.5)
        + l("M50 47L53 72", tint("aqua"), 1.6)
        + disk(50, 50, 4, "milk"),
    )
    add(
        "org.gnome.Todo org.kde.marknote-tasks ticktick",
        "mint",
        l("M50 20A30 30 0 1 0 80 50", "milk", 6)
        + l("M35 46L49 60L77 26", tint("mint"), 6),
    )
    add(
        "preferences-system-users",
        "ice",
        disk(43, 32, 10, "ink")
        + disk(66, 36, 8)
        + pane("M23 48H60V60A18.5 18.5 0 0 1 23 60Z", "ink")
        + pane("M64 49H76V61Q76 72 61 72Q65 63 64 49Z"),
    )
    add(
        "system-software-install",
        "blue",
        l("M37 37V31A13 13 0 0 1 63 31V37", "glass", 5)
        + panel(21, 33, 58, 46, 7)
        + l("M50 44V66M40 56L50 66L60 56", tint("blue"), 5),
    )
    add(
        "utilities-terminal",
        "mint",
        panel(17, 25, 66, 50, 9)
        + l("M30 40L42 50L30 60M49 61L66 61.01", tint("mint"), 5),
    )
    add(
        "utilities-terminal-emulator",
        "ice",
        l("M24 33L44 50L24 67M50 67L75 67.01", "ink", 7),
    )
    add(
        "utilities-system-monitor",
        "aqua",
        disk(50, 50, 31) + l("M18 53H34L42 36L52 65L61 45L67 53H82", tint("aqua"), 4.3),
    )
    add(
        "utilities-search",
        "ice",
        ring(44, 44, 22, 6, "ink") + pane("M57 63L64 56L82 74Q87 80 79 84Z"),
    )
    add(
        "internet-chat",
        "mint",
        pane("M20 80L25 66A30 30 0 1 1 39 77Z", "glass" if v.dark else "milk")
        + disk(40, 46, 3, "ink")
        + disk(60, 46, 3, "ink")
        + l("M39 56Q50 68 61 56", tint("mint") if v.dark else "ink", 4.6),
    )
    add(
        "accessories-calculator",
        "amber",
        panel(20, 20, 60, 60, 14)
        + l("M29 36H43M36 29V43M57 31L67 41M67 31L57 41M29 63H43", "ink", 3.8)
        + l("M56 59L70 59.01M56 67L70 67.01", tint("amber"), 4),
    )
    add(
        "multimedia-video-player youtube",
        "red",
        panel(17, 27, 66, 46, 14)
        + pane("M44 40Q44 37 47 39L61 48Q64 50 61 52L47 61Q44 63 44 60Z", tint("red")),
    )
    pin = (
        pane(
            "M50 85C42 71 24 53 24 40A26 26 0 0 1 76 40C76 53 58 71 50 85Z",
            tint("mint"),
        )
        + pane("M24 40Q24 18 46 14L67 21L33 62Z", "blue")
        + pane("M33 62L67 21Q75 27 75 37L42 74Z", "gold")
        + disk(50, 40, 10, "milk")
    )
    add("org.kde.marble.desktop", "mint", pin)
    add(
        "firefox org.mozilla.firefox",
        "amber",
        disk(50, 52, 25, "deep" if v.dark and v.mono else tint("violet"))
        + pane(
            "M33 28Q22 43 41 44L50 49Q40 49 34 56Q45 72 62 59Q73 49 56 31Q51 25 55 14Q59 21 69 27C97 50 74 94 39 80Q10 70 20 33L24 40Z",
            "amber" if not v.mono else "milk",
        )
        + pane(
            "M20 46Q26 76 54 72Q74 69 81 49Q78 82 49 82Q22 81 20 46Z",
            "red" if not v.mono else "sheet",
        ),
    )
    # Pages, reading and tools
    add(
        "accessories-text-editor",
        "blue",
        panel(22, 18, 49, 63, 7)
        + l("M32 34H60M32 44H52M32 54H43", "ink", 3.7)
        + pane("M44 75L47 64L75 36Q78 33 82 37Q86 41 83 44L55 72Z", tint("blue")),
    )
    add(
        "applications-development",
        "ice",
        l("M34 32L16 50L34 68M66 32L84 50L66 68", "ink", 6)
        + l("M56 22L44 78", "milk", 6),
    )
    clip = panel(24, 23, 52, 58, 7) + panel(38, 17, 24, 13, 6, "ink")
    add("klipper", "ice", clip + l("M34 43H64M34 54H60M34 65H50", "ink", 3.6))
    add(
        "ark",
        "amber",
        panel(20, 22, 60, 59, 9)
        + panel(17, 20, 66, 14, 5, tint("amber"))
        + "".join(r(42 + 6 * (i % 2), 36 + i * 5, 10, 4, 1, "ink") for i in range(5))
        + panel(43, 60, 14, 14, 4, "ink"),
    )
    add(
        "org.kde.kwalletmanager",
        "red",
        "".join(
            panel(21, 22 + i * 6, 58, 34, 6, c)
            for i, c in enumerate(("red", "rose", "amber"))
        )
        + pane("M18 45H39C40 57 60 57 61 45H82V71Q82 79 74 79H26Q18 79 18 71Z", "milk"),
    )
    add(
        "utilities-keyring",
        "gold",
        ring(38, 38, 17, 9, tint("gold"))
        + l("M50 50L78 78M63 63L71 55M71 71L78 64", "ink", 7),
    )
    add(
        "org.kde.kleopatra",
        "ice",
        pane("M50 15L79 25V42Q79 70 50 85Q21 70 21 42V25Z")
        + disk(50, 42, 9, "ink")
        + pane("M47 45L44 63H56L53 45Z", "ink"),
    )
    add(
        "org.kde.khelpcenter",
        "blue",
        disk(50, 50, 32)
        + l("M39 40C40 22 70 31 58 45Q49 50 49 56", tint("blue"), 6)
        + disk(49, 67, 3.5, "ink"),
    )
    add(
        "org.kde.filelight",
        "violet",
        ring(50, 50, 27, 8)
        + ring(50, 50, 15, 8, "ink")
        + l("M50 23A27 27 0 0 1 76 56", tint("violet"), 8)
        + l("M50 65A15 15 0 0 0 64 44", "milk", 8),
    )
    add(
        "org.kde.partitionmanager",
        "mint",
        panel(17, 26, 66, 48, 9)
        + panel(22, 32, 17, 36, 4, tint("mint"))
        + panel(42, 32, 20, 36, 4, "ink")
        + panel(65, 32, 12, 36, 4, "milk"),
    )
    add(
        "org.kde.isoimagewriter",
        "blue",
        disk(41, 43, 24)
        + ring(41, 43, 7, 4, "ink")
        + panel(60, 32, 15, 18, 2, "milk")
        + panel(54, 45, 27, 35, 5, tint("blue"))
        + disk(67, 70, 3, "milk"),
    )
    add(
        "kbackup",
        "aqua",
        l("M22 43A29 29 0 1 1 28 71", "ink", 5)
        + pane("M14 35L36 44L18 54Z", tint("aqua"))
        + l("M51 32V52L64 59", tint("aqua"), 5),
    )
    add(
        "anaconda",
        "mint",
        panel(18, 56, 64, 21, 6)
        + disk(69, 67, 3, "ink")
        + l("M50 19V56M35 41L50 56L65 41", tint("mint"), 7),
    )
    add(
        "firewall-config",
        "red",
        pane(
            "M50 82C10 76 24 39 34 33Q33 44 42 45Q56 30 47 14Q69 23 65 47L75 36Q90 75 50 82Z",
            tint("red"),
        )
        + pane("M50 81Q31 73 51 48Q70 73 50 81Z", "amber" if not v.mono else "glass"),
    )
    add(
        "skanpage",
        "aqua",
        panel(26, 18, 48, 63, 6)
        + l("M34 31H66M34 39H55M34 61H57M34 69H65", "ink", 3.2)
        + panel(15, 46, 70, 8, 4, tint("aqua")),
    )
    add(
        "plasma-welcome",
        "violet",
        pane("M50 14Q53 46 82 49Q53 53 50 85Q46 53 15 49Q46 45 50 14Z", tint("violet"))
        + pane("M70 15Q71 25 81 26Q71 28 70 38Q68 28 59 26Q68 25 70 15Z", "milk"),
    )

    # Suite pages share a folded corner and unique contents.
    page = pane("M25 25Q25 18 32 18H55L75 38V75Q75 82 68 82H32Q25 82 25 75Z")
    for app, tone, sign in [
        ("writer", "blue", l("M35 44H65M35 54H65M35 64H56", "ink", 4)),
        (
            "calc",
            "mint",
            r(34, 42, 32, 28, 2, "none", "ink", 3)
            + l("M35 51H65M35 60H65M45 42V70M55 42V70", "ink", 2.3),
        ),
        (
            "draw",
            "gold",
            rot(panel(33, 43, 23, 23, 4, "ink"), -18, 44, 55)
            + disk(56, 59, 11, "milk"),
        ),
        (
            "impress",
            "red",
            panel(33, 41, 34, 22, 4, "ink")
            + l("M50 64V68M42 71L50 68L58 71", "ink", 3.2)
            + p("M46 46L57 52L46 58Z", "glass"),
        ),
        ("math", "ice", l("M63 45V42H38L51 55L38 68H63V65", "ink", 4.5)),
        (
            "base",
            "violet",
            pane("M34 46V64C34 74 66 74 66 64V46Z", "ink")
            + pane("M34 46C34 36 66 36 66 46S34 56 34 46Z", "milk")
            + l("M35 55C35 63 65 63 65 55", "glass", 2),
        ),
        (
            "startcenter",
            "ice",
            "".join(
                panel(x, y, 13, 13, 3, c)
                for x, y, c in [
                    (35, 41, "blue"),
                    (51, 41, "mint"),
                    (35, 57, "red"),
                    (51, 57, "gold"),
                ]
            ),
        ),
    ]:
        add(
            "libreoffice-" + app,
            tone,
            page + pane("M55 18V31Q55 38 62 38H75Z", tint(tone)) + sign,
        )
    add(
        "okular",
        "red",
        page
        + pane("M55 18V31Q55 38 62 38H75Z", "milk")
        + ring(49, 51, 14, 5, tint("red"))
        + l("M60 62L76 78", "ink", 6),
    )
    add(
        "preferences-desktop-display",
        "aqua",
        panel(16, 22, 68, 46, 6, tint("aqua")) + l("M50 69V78M35 78H65", "ink", 5),
    )
    # Media and creation
    add(
        "koko",
        "blue",
        rot(panel(22, 22, 55, 55, 8), -12)
        + rot(
            panel(23, 22, 55, 55, 8, "milk")
            + disk(39, 38, 6, tint("amber"))
            + pane(
                "M24 66L40 50L49 58L61 44L77 61V69Q77 76 70 76H30Q24 76 24 69Z",
                tint("blue"),
            ),
            9,
        ),
    )
    add(
        "spectacle",
        "red",
        "".join(
            rot(l("M20 37V26Q20 20 26 20H37", "ink", 5), angle)
            for angle in range(0, 360, 90)
        )
        + disk(50, 50, 16, tint("red")),
    )
    add(
        "kdenlive",
        "blue",
        panel(16, 23, 68, 54, 7)
        + pane("M44 39L61 50L44 61Z", tint("blue"))
        + "".join(
            panel(x, y, 8, 7, 2, "ink") for y in (27, 66) for x in (22, 38, 54, 70)
        ),
    )
    add(
        "obs",
        "ice",
        ring(50, 50, 31, 4)
        + "".join(
            rot(
                pane(
                    "M50 22C27 30 35 60 54 59C61 59 68 55 69 49C52 62 34 41 50 22Z",
                    "ink",
                ),
                i,
            )
            for i in (0, 120, 240)
        ),
    )
    add(
        "applications-games",
        "violet",
        pane(
            "M17 63L21 41Q24 29 37 30H63Q76 29 79 41L83 63Q83 83 63 61H37Q17 83 17 63Z"
        )
        + l("M28 45H42M35 38V52", "ink", 4)
        + disk(62, 49, 4, tint("violet"))
        + disk(71, 41, 4, "ink"),
    )
    bars = "".join(
        panel(22 + 8.5 * i, 50 - h / 2, 5, h, 2.5, c)
        for i, (h, c) in enumerate(
            [
                (16, "glass"),
                (32, "milk"),
                (45, "ink"),
                (27, "glass"),
                (38, "ink"),
                (28, "milk"),
                (14, "glass"),
            ]
        )
    )
    add("audacious", "amber", bars)
    add(
        "audacity",
        "blue",
        l("M21 58V46A29 29 0 0 1 79 46V58", tint("blue"), 6)
        + panel(16, 47, 12, 25, 5, "ink")
        + panel(72, 47, 12, 25, 5, "ink")
        + shift(scale(bars, 0.6), 0, 6),
    )
    add(
        "audio-input-microphone-app",
        "rose",
        panel(38, 17, 24, 42, 12, tint("rose"))
        + l("M28 46A22 22 0 0 0 72 46M50 68V80M39 80H61", "ink", 5),
    )
    add(
        "applications-multimedia",
        "rose",
        pane("M38 64V31L71 23V57H65V37L44 42V64Z", tint("rose"))
        + disk(35, 64, 9, "ink")
        + disk(62, 57, 9, "ink"),
    )
    add(
        "rhythmbox",
        "amber",
        panel(27, 17, 46, 66, 10)
        + disk(50, 33, 7, "ink")
        + ring(50, 60, 13, 5, tint("amber")),
    )
    add(
        "amarok",
        "blue",
        pane(
            "M17 60L32 42L35 20L48 30L64 18L70 40L83 53L74 79L52 67L29 72Z",
            tint("blue"),
        )
        + pane("M39 47L47 49L41 53Z M18 60L29 58L23 66Z", inset)
        + pane("M63 38L77 55L72 69L52 57Z"),
    )
    add(
        "vlc",
        "amber",
        pane("M21 74L31 66L46 20Q50 15 54 20L69 66L79 74L50 83Z", tint("amber"))
        + pane(
            "M41 35Q50 40 59 35L62 44Q50 49 38 44ZM35 53Q50 60 65 53L68 62Q50 69 32 62Z",
            "milk",
        ),
    )
    add(
        "wireshark",
        "blue",
        pane("M18 70C37 59 32 28 72 18Q51 49 82 70Z", tint("blue"))
        + pane("M16 67Q33 59 50 67T84 65Q73 80 50 75T16 67Z", "milk"),
    )
    add(
        "strawberry",
        "red",
        pane("M50 83Q28 73 21 48C12 15 88 15 79 48Q72 73 50 83Z", tint("red"))
        + pane("M50 39L27 24L43 25L50 15L57 25L73 24Z", "mint")
        + "".join(
            disk(x, y, 2, inset)
            for x, y in [(34, 46), (49, 46), (65, 46), (42, 58), (58, 58), (50, 68)]
        ),
    )
    add(
        "org.inkscape.Inkscape",
        "ice",
        pane("M50 17L76 58L60 72H40L24 58Z", "ink")
        + l("M50 20L50.01 47", "#232633" if v.dark else "#fafafa", 2.5)
        + disk(50, 48, 5, "deep" if v.dark else "milk")
        + panel(34, 71, 32, 9, 3),
    )
    add(
        "blender",
        "amber",
        pane(
            "M17 40L41 39L28 30Q23 24 32 24L51 30L43 21Q41 15 47 18L77 37C99 55 74 87 48 79Q29 72 30 56L19 62Q10 64 15 57L25 47H16Q10 43 17 40Z",
            tint("amber"),
        )
        + disk(58, 55, 16, "milk")
        + disk(58, 55, 11, "blue"),
    )
    add(
        "kcolorchooser",
        "rose",
        "".join(
            rot(panel(20, 18, 19, 62, 8, c), i * 23, 30, 70)
            for i, c in enumerate(("rose", "amber", "gold", "mint", "blue"))
        )
        + disk(30, 70, 4, "milk"),
    )

    # Communication and online services
    for names, palette in [
        (
            "google-chrome google-chrome-stable com.google.Chrome",
            ("red", "gold", "mint"),
        ),
        ("org.chromium.Chromium chromium-browser chromium", ("ice", "aqua", "blue")),
    ]:
        add(
            names,
            "blue",
            "".join(
                rot(pane("M23 34A31 31 0 0 1 78 36H50L38 60Z", c), i * 120)
                for i, c in enumerate(palette)
            )
            + disk(50, 50, 14, "milk")
            + disk(50, 50, 11, "blue"),
        )
    add(
        "discord",
        "violet",
        pane(
            "M16 67Q17 45 28 30L40 26L43 32Q50 30 57 32L60 26L72 30Q83 45 84 67Q77 73 66 76L61 70L68 65Q50 72 32 65L39 70L34 76Q23 73 16 67Z",
            tint("violet"),
        )
        + disk(38, 50, 6, inset)
        + disk(62, 50, 6, inset),
    )
    add(
        "org.telegram.desktop",
        "aqua",
        pane("M18 45L80 20L69 79L48 63L36 74L33 55Z", tint("aqua"))
        + pane("M33 55L71 28L42 59L36 74Z", inset),
    )
    add(
        "signal-desktop",
        "blue",
        pane("M30 70L33 61A21 21 0 1 1 39 68Z", tint("blue"))
        + l("M19 81L23 63A30 30 0 1 1 38 77Z", "ink", 3).replace(
            "<path ", '<path stroke-dasharray="5 6" '
        ),
    )
    add(
        "git",
        "red",
        rot(panel(25, 25, 50, 50, 6, tint("red")), 45)
        + l("M37 28L63 54M49 40V65", inset, 4)
        + "".join(disk(x, y, 4, inset) for x, y in [(49, 40), (63, 54), (49, 65)]),
    )
    add(
        "nextcloud",
        "blue",
        ring(50, 50, 15, 6, tint("blue"))
        + ring(23, 50, 7, 5, "ink")
        + ring(77, 50, 7, 5, "ink"),
    )
    add(
        "internet-services",
        "blue",
        pane("M27 70A16 16 0 1 1 28 38A23 23 0 0 1 72 40A15 15 0 0 1 73 70Z")
        + l("M39 50L50 61L61 50M50 61V37", tint("blue"), 5),
    )
    add(
        "preferences-system-network",
        "ice",
        l("M20 41Q50 16 80 41M30 52Q50 35 70 52M40 63Q50 54 60 63", "ink", 6)
        + disk(50, 73, 4, "ink"),
    )
    phone = (
        panel(21, 18, 38, 64, 8)
        + panel(32, 23, 16, 3, 1.5, "ink")
        + disk(40, 75, 2, "ink")
    )
    add(
        "kdeconnect-sms",
        "mint",
        phone
        + pane(
            "M44 42Q44 36 51 36H76Q82 36 82 42V58Q82 64 74 64L76 72L64 64H51Q44 64 44 57Z",
            tint("mint"),
        ),
    )
    add(
        "org.kde.kdeconnect.app",
        "aqua",
        shift(phone, 15, 0)
        + panel(21, 40, 27, 42, 6, tint("aqua"))
        + l("M23 32Q25 21 35 19M67 82Q79 81 81 67", "ink", 3.5),
    )
    add(
        "org.qbittorrent.qBittorrent",
        "blue",
        ring(37, 50, 10, 5, "ink")
        + ring(64, 50, 10, 5, tint("blue"))
        + l("M47 40V72", "#d6def0" if v.dark else "#444857", 5)
        + l("M54 28V60", "#809dec", 5),
    )
    add(
        "steam",
        "ice",
        disk(50, 50, 32)
        + ring(62, 38, 12, 6, "ink")
        + ring(37, 63, 9, 4, "ink")
        + l("M18 55L37 63M44 57L53 47", "ink", 8),
    )
    add(
        "virtualbox",
        "blue",
        pane("M50 16L80 33V67L50 84L20 67V33Z")
        + pane("M20 33L50 16L80 33L50 50Z", "milk")
        + pane("M50 50L80 33V67L50 84Z", tint("blue")),
    )
    return a


def services(v):
    """Extra launcher names for desktop clients and web apps."""
    a = {}
    inset = "deep" if v.dark and v.mono else "milk"

    def add(names, hue, body):
        for name in names.split():
            a[name] = (hue, body)

    def focus(hue):
        return "ink" if v.mono else hue

    add(
        "instagram",
        "violet",
        r(21, 21, 58, 58, 17, "none", "glass", 5)
        + ring(50, 50, 13, 4.5, focus("violet"))
        + disk(67, 33, 3, focus("violet")),
    )
    add(
        "teams teams-for-linux com.github.IsmaelMartinez.teams_for_linux",
        "violet",
        disk(63, 32, 9)
        + panel(50, 45, 29, 29, 10)
        + disk(40, 29, 12, focus("violet"))
        + pane("M20 46H59V62A19.5 19.5 0 0 1 20 62Z", "ink"),
    )
    add(
        "dropbox",
        "blue",
        "".join(
            pane(f"M{x - 15} {y}l15-10 15 10-15 10Z", c)
            for x, y, c in [
                (34, 30, "ink"),
                (66, 30, "ink"),
                (34, 51, "ink"),
                (66, 51, "ink"),
                (50, 70, "glass"),
            ]
        ),
    )
    add(
        "whatsapp WhatsApp",
        "mint",
        l("M23 78L26 64A29 29 0 1 1 39 77L23 78", "glass", 4.8)
        + pane(
            "M39 34Q42 32 44 36L47 42L43 47Q47 55 54 56L59 52L66 56Q69 58 65 62C56 75 24 43 39 34Z",
            focus("mint"),
        ),
    )
    add(
        "soundcloud",
        "amber",
        "".join(
            panel(18 + i * 7, 66 - h, 4.5, h, 2, c)
            for i, (h, c) in enumerate(
                [(10, "glass"), (18, "glass"), (25, "milk"), (33, "milk")]
            )
        )
        + pane("M46 66V35Q66 28 71 49A9 9 0 1 1 74 66Z", focus("amber")),
    )
    add(
        "notion notion-app",
        "ice",
        l("M29 23L69 77M29 23V77M69 23V77M22 23H34M22 77H36M62 23H76", "ink", 6),
    )
    add(
        "google-drive",
        "ice",
        pane("M19 64L43 21H59L33 79Z", "ink")
        + pane("M43 21H59L83 64L68 78Z", "milk")
        + pane("M19 64H83L68 79H33Z", "glass"),
    )
    add(
        "reddit",
        "red",
        disk(21, 51, 7)
        + disk(79, 51, 7)
        + l("M50 40Q47 22 66 22", "glass", 4)
        + disk(67, 22, 6, focus("red"))
        + g(disk(50, 55, 31, focus("red")), "translate(0 12.1) scale(1 .78)")
        + disk(38, 51, 4, inset)
        + disk(62, 51, 4, inset)
        + pane("M40 62H60Q50 74 40 62Z", inset),
    )
    add(
        "org.kde.crow-translate crow-translate",
        "aqua",
        pane(
            "M40 41H78Q85 41 85 48V74Q85 80 78 80H74L75 87L64 80H46Q40 80 40 74Z",
            focus("aqua"),
        )
        + pane(
            "M16 24Q16 17 23 17H53Q60 17 60 24V50Q60 57 53 57H36L24 65V57Q16 57 16 50Z",
            "milk",
        )
        + l("M30 45L38 27L46 45M33 39H43", "deep", 3.6)
        + l("M61 51V55M51 56H73M55 57Q59 67 70 71M68 57Q64 67 54 71", inset, 3),
    )
    return a
