"""CX Splash. Geometry is in a 100-unit canvas, with no fonts, filters or bitmaps."""

from variants import TONES, monochrome

PALETTE = {
    "chrome": "636777 fffefa c4cfde 7c8493 464550 a3a4ad",
    "ocean": "9ce8ff 4ca7ff 2161ea 1134a4",
    "jade": "68eb9c 17b567 007646 008a63",
    "indigo": "93b5ff 6369f2 463ac1 6356df",
    "orchid": "fab3ff fa62c3 ae3de0 8c53ff",
    "red": "ff9082 ff443b e62532 ff5351",
    "cherry": "af493e 78080c 510009 83040c",
    "green": "c9ff72 7fed23 53b612 75d530",
    "blue": "7be5ff 28afff 098af7 49b5ff",
    "lake": "d2f5ff 8abada 679ac4 95c7e1",
    "leather": "e4bca7 b78574 966a5a b58977",
    "gold": "ffec87 ffcb29 ffad0d ffc449",
    "sun": "fff697 ffdd20 f6ad00 ffe03e",
    "box": "f7eed8 d7caaf c5b79e d8cbb3",
    "snow": "ffffff f8f8f7 e8e7e9 f9f9f9",
    "gray": "a3a3a5 686867 5b5b5d 79797b",
    "coal": "565556 202022 101013 363537",
    "tin": "e9f8fe bfcbd0 989fa3 c2c7ca",
    "lilac": "fff2ff ebcde9 ccaecb e2cce6",
    "purple": "d9a1ff 9c69f5 7041c8 a375f6",
    "mint": "a7ffee 45c9bb 098b89 3dc2bc",
    "peach": "ffdc82 ff903d ee442e ff8251",
    "pink": "ffb4db fc509b d71a64 ff5493",
    "ink": "7c88a3 38435b 151a2c 384359",
    "paper": "ffffff fff3e4 fde5b9",
    "glass": "ffffff fcfbff c8dcf3",
    "shell": "ffffff fbe3dd ffc0bb",
    "metal": "ffffff f5f5f5 b0b0b2 dedfe1",
    "iron": "a5a5a6 5f6064 27272a 505051",
    "grip": "414348 595b60 c5c7cc",
    "key": "444446 535354 606064",
    "copper": "ffe88c ff9627 eb5404 ff850b",
    "leaf": "a4ff61 5dde1f 29ab05 56d924",
    "rose": "ffbcdb ff7588 ff3157 dc105b",
    "apple": "ffffff f0ffd8 c2ef9e",
    "stamp": "ff6856 f5ca65 38cfae 1373b2",
    "ruby": "ffb49a ff4b44 c20b17 fc3a32",
    "pearl": "fffaff ead5ff b482ce",
    "grape": "86599e 5e416d 412948 65436e",
    "aqua": "b5ffff 3ed4ff 217cf9",
    "night": "495169 22263b 141728 2c3349",
    "steel": "5f636b 30363f 171b21 444956",
    "warm": "937850 6c523d 43332a 685141",
}


def gradient(k, colors, attrs='x2="0" y2="1"', radial=False):
    t = "radialGradient" if radial else "linearGradient"
    colors = colors.split()
    return (
        f'<{t} id="{k}" {attrs}>'
        + "".join(
            f'<stop offset="{i / (len(colors) - 1):.4f}" stop-color="#{c[:6]}" stop-opacity="{int(c[6:] or "ff", 16) / 255:.3f}"/>'
            for i, c in enumerate(colors)
        )
        + f"</{t}>"
    )


def color(c):
    return (
        c if c.startswith("#") or c in ("none", "currentColor") else "url(#" + c + ")"
    )


def g(s, t="", o=1):
    return f'<g opacity="{o}"' + (f' transform="{t}"' if t else "") + ">" + s + "</g>"


def shift(s, x, y, o=1):
    return g(s, f"translate({x} {y})", o)


def rot(s, a, x=50, y=50):
    return g(s, f"rotate({a} {x} {y})")


def scale(s, k, x=50, y=50):
    return g(s, f"translate({x} {y}) scale({k}) translate({-x} {-y})")


def p(d, c="currentColor", edge="none", w=0.7):
    return (
        f'<path d="{d}" fill="{color(c)}" stroke="{color(edge)}" stroke-width="{w}"/>'
    )


def l(d, c, w=1):
    return p(d, "none", c, w)


def o(x, y, r, c, e="none", w=0.7):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color(c)}" stroke="{color(e)}" stroke-width="{w}"/>'


def r(x, y, w, h, rad, c, e="none", sw=0.7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{color(c)}" stroke="{color(e)}" stroke-width="{sw}"/>'


def sq(x=3, y=3, w=94, h=94):
    # Smoothly enter the straight edges, with extra room at the corners for the rim.
    return f"M{x + w / 2} {y}h{0.1 * w}c{0.30 * w} 0 {0.4 * w} {0.10 * h} {0.4 * w} {0.4 * h}v{0.2 * h}c0 {0.3 * h} {-0.1 * w} {0.4 * h} {-0.4 * w} {0.4 * h}h{-0.2 * w}c{-0.30 * w} 0 {-0.4 * w} {-0.1 * h} {-0.4 * w} {-0.4 * h}v{-0.2 * h}c0 {-0.30 * h} {0.10 * w} {-0.4 * h} {0.4 * w} {-0.4 * h}Z"


def lift(d, c, amount=1):
    return "".join(
        shift(p(d, "#250e19", "#250e19", w), 0, y, a * amount)
        for w, y, a in [
            (7, 2.6, 0.026),
            (4.5, 2.2, 0.055),
            (2.5, 1.8, 0.095),
            (0.9, 1, 0.19),
        ]
    ) + p(d, c, "rim", 0.8)


def bead(x, y, w, c):
    return (
        o(x, y + 1, w + 0.6, "#231828" if c == "key" else "shade")
        + o(x, y, w, c, "rim")
        + o(x, y, w, "shine")
    )


def plate(mat, dark):
    mat = (
        {
            "snow": "night",
            "lilac": "grape",
            "tin": "steel",
            "box": "warm",
            "lake": "ink",
            "gray": "steel",
            "leather": "warm",
        }.get(mat, mat)
        if dark
        else mat
    )
    case = p(sq(), mat) + p(sq(), "shade") + p(sq(), "wall")
    if dark:
        case += g(p(sq(), "#100825"), "", 0.20)
    # A wide satin roll, two narrow speculars, then reflected light on the foot.
    case += p(sq(4, 4, 92, 92), "shine")
    for inset, width, alpha in [
        (5.8, 4, 0.10),
        (4.9, 2.2, 0.17),
        (4.25, 1.2, 0.35),
        (3.85, 0.7, 0.64),
    ]:
        case += g(
            l(sq(inset, inset, 100 - inset * 2, 100 - inset * 2), "bevel", width),
            "",
            alpha,
        )
    return case + l(sq(), "border", 0.95)


def art(name, mat, body, dark, mono=False):
    def paint(k, colors, *args):
        if mono and k in TONES:
            colors = " ".join(v * 3 for v in TONES[k].split())
        return gradient(k, colors, *args)

    data = (plate(mat, dark) if mat else "") + body
    defs = {k: paint(k, v) for k, v in PALETTE.items() if f"#{k})" in data}
    defs.update(
        rim=gradient("rim", "ffffffef ffffff47 150e2622 ffffff81"),
        bevel=gradient("bevel", "ffffffed ffffff37 ffffff00 1b0b2608 200d2f4c"),
        wall=gradient(
            "wall", "211a2c28 ffffff09 ffffff00 12001800 24123028", 'x2="1" y2="0"'
        ),
        border=gradient(
            "border",
            "2e132495 2916344a 1609205e" if not dark else "ffffff8a ffffff22 000000ae",
        ),
        shine=gradient(
            "shine",
            "ffffff70 ffffff33 ffffff00",
            'cx=".42" cy="0" r=".69" gradientTransform="translate(0 0) scale(1 .50)"',
            True,
        ),
        shade=gradient(
            "shade",
            "00000000 00000000 0c001311 0e001850",
            'cx=".5" cy=".5" r=".71"',
            True,
        ),
    )
    defs = {k: v for k, v in defs.items() if f"#{k})" in data}
    for k, colors, angle in [
        ("foil", "626979 e3f6ff 9ba2b1 8c939f edf7ff 555967", 'x2=".96" y2=".25"'),
        (
            "rainbow",
            "ff479000 72caff22 ad84ff60 7eeaffab ffea86ad ff7f8767 ffd77600",
            'x2=".51" y2=".18" x1=".09" y1=".55"',
        ),
        ("glint", "ffffff00 ffffff27 ffffffc3 ffffff26 ffffff00", 'x2="1" y2="0"'),
    ]:
        if f"#{k})" in data:
            defs[k] = gradient(k, colors, angle)
    for k, s, attr in [
        ("petal", "ffff93 ffb82b ff6d3e f43353 d42350", 'cx=".43" cy=".38" r=".67"'),
        ("lens", "a0b3fa 543397 121231 060817 212647", 'cx=".56" cy=".64" r=".62"'),
        ("crt", "204917 122e0e 061804 020702", 'cx=".5" cy=".5" r=".63"'),
        ("scope", "132e59 0b1931 030418", 'cx=".5" cy=".45" r=".62"'),
        (
            "disc",
            "fbfbff 878c95 484954 999eab e4eefc 777a83",
            'cx=".48" cy=".48" r=".61"',
        ),
        ("sunset", "fff8a1 ffad37 e84539 9e365b", 'cx=".22" cy=".60" r=".77"'),
        ("hole", "570d12 890708 a71c20", 'cx=".42" cy=".14" r=".86"'),
    ]:
        if f"#{k})" in data:
            defs[k] = paint(k, s, attr, True)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 100 100" stroke-linejoin="round" stroke-linecap="round">\n<title>{name}</title>\n<defs>\n'
        + "\n".join(defs.values())
        + "\n</defs>\n"
        + data
        + "\n</svg>\n"
    )

    return monochrome(svg) if mono else svg


def signature(dark, mono=False):
    icons = {}

    def add(names, mat, body):
        for n in names.split():
            icons[n] = (mat, body)

    grid = "".join(
        lift(sq(x - 0.6, y - 0.9, 12, 12), "snow", 0.8)
        for y in [24, 44, 64]
        for x in [24, 44, 64]
    )
    add("cx-splash start-here-kde-plasma cx-skeu cx-simple", "lilac", grid)
    disc = o(50, 51, 39, "#15151b") + o(50, 50, 38, "disc", "rim", 1.5)
    for angle in (0, 180):
        disc += rot(p("M50 50L14 40A37.4 37.4 0 0 1 70 18Z", "rainbow"), angle + 90)
    disc += g(o(50, 50, 37, "glint"), "rotate(41 50 50)", 0.47)
    disc += (
        o(50, 50, 36.5, "none", "rim")
        + o(50, 50, 16, "grip", "rim", 1.25)
        + o(50, 50, 13, "iron", "rim")
        + o(50, 50, 7, "#202027", "#b0afba", 0.9)
        + lift("M96.5 35H68Q59 35 59 44V56Q59 65 68 65H96.5Z", "pink")
        + l("M63 39Q65 37 69 37H95", "#ff99bc", 1.2)
    )
    add("audio-player multimedia-player", "coal", disc)
    cal = lift(sq(15, 18, 70, 68), "iron" if dark else "paper")
    cal += lift(sq(15, 16, 70, 68), "night" if dark else "shell", 0.55)
    for x in (33, 50, 67):
        cal += r(x - 4.7, 15, 9.4, 12, 4, "#5c3b40") + r(
            x - 4, 11, 8, 14, 4, "chrome", "rim"
        )
    for i in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
        x, y = 30.5 + i % 4 * 13, 40 + i // 4 * 13
        cal += o(x, y + 0.7, 5.4 if i == 6 else 3.3, "#fff2eb") + o(
            x,
            y,
            5.4 if i == 6 else 3.3,
            ("ruby" if dark else "#502a31") if i == 6 else ("pearl" if dark else "key"),
        )
    if mono and dark:
        cal += o(56.5, 53, 5, "night", "#fff", 1.9)
    add("office-calendar", "red", cal)
    clock = o(50, 51, 40, "#a51c20") + o(
        50, 50, 39, "night" if dark else "shell", "rim"
    )
    clock += "".join(
        rot(l("M50 16v1.7", "#7b778b" if dark else "#d6a7a3", 1), i * 6)
        for i in range(60)
        if i % 5
    )
    for i in range(12):
        clock += rot(
            l(
                "M50 17V" + ("24" if i % 3 == 0 else "19"),
                "#c1c5d7" if dark else "#ae7d78",
                4,
            ),
            i * 30,
        )
    clock += (
        l("M33 40L50 50L78 34", "#ffffff" if dark else "#343236", 4)
        + l("M44 45L69 68", "#ff5741", 1.4)
        + o(50, 50, 6, "key", "#1d1519")
        + o(50, 50, 3, "#b66561")
    )
    add("clock", "red", clock)
    claw = (
        r(41, 3, 18, 20, 1, "iron")
        + lift(
            "M46 19L17 35L21 58Q24 65 28 57L30 42L50 30L70 42L72 57Q76 65 79 58L83 35L54 19Z",
            "grip",
        )
        + lift("M35 14H65L63 25L57 32H43L37 25Z", "iron")
        + lift(sq(28, 44, 44, 43), "red")
    )
    claw += g(
        l(
            "M39 46V85M50 45V86M61 46V85M30 55H70M29 66H71M30 77H70M35 50L65 80M35 80L65 50",
            "#ffb7a0",
            2,
        ),
        "",
        0.23,
    )
    if mono:
        claw += p(sq(28, 44, 44, 43), "none", "metal", 1.5)
    add("applications-games", "cherry", claw)
    photo = lift(sq(13, 13, 74, 74), "sunset") + o(30, 53, 6, "#fff6a3")
    photo += p("M14 59H56V86H29Q14 86 14 70Z", "stamp") + l(
        "M17 60H42M21 64H34M26 69H43", "#ffdf76", 1.6
    )
    for tilt, x, y in [(-8, 49, 29), (13, 69, 24)]:
        palm = p("M0 0Q-9 20 -4 39H0Q-6 18 0 0", "#551b36")
        for a in (-92, -49, -12, 29, 65, 112):
            palm += rot(p("M0 0Q2-14 15-11Q7-9 0 1", "#591931"), a, 0, 0)
        photo += shift(rot(palm, tilt, 0, 0), x, y)
    photo += (
        o(67, 69, 25, "shade")
        + o(67, 68, 24, "foil", "#171623")
        + o(67, 68, 20, "key", "#161523")
        + o(67, 68, 14, "lens", "#050512", 2)
        + g(o(63, 62, 8, "shine"), "", 0.7)
        + o(63, 62, 2.4, "#efe0ff")
        + o(70, 75, 1.6, "#8b9cec")
    )
    add("camera-photo", "snow", photo)
    calc = ""
    for i, (x, y) in enumerate([(30, 30), (70, 30), (30, 70), (70, 70)]):
        calc += o(x, y + 1, 16.7, "#aaaaaa") + o(
            x, y, 16.5, "copper" if i == 3 else "key", "rim"
        )
        calc += shift(
            l(
                [
                    "M-6 0H6M0 -6V6",
                    "M-4 -4L4 4M4 -4L-4 4",
                    "M-6 0H6",
                    "M-6 -4H6M-6 4H6",
                ][i],
                "#a1360c" if i == 3 else "#fdfafa",
                3.6,
            ),
            x,
            y,
        )
    add("accessories-calculator", "gray", calc)
    head = o(56, 39, 11.5, "currentColor") + p(
        "M34 70C36 49 76 49 78 70Q78 75 73 75H39Q34 75 34 70Z"
    )
    add(
        "preferences-system-users",
        "leather",
        g(l("M18 11V89", "#4f261f", 1.4), "", 0.6)
        + g(l("M19 11V89", "#ffdac0"), "", 0.55)
        + g(
            l("M22 14V86", "#ffebc9", 0.8).replace(
                "<path ", '<path stroke-dasharray="2 2" '
            ),
            "",
            0.65,
        )
        + g(shift(head, 0, 1.4), "translate(0 0)", 0.32).replace(
            "currentColor", "#ffffff"
        )
        + head.replace("currentColor", "#ffdbaf" if dark else "#663220"),
    )
    flower = "M50 19C61 19 59 25 72 29S81 44 83 53S93 73 75 79S61 80 51 87S33 87 27 78S11 69 15 53S24 46 29 32S41 19 50 19Z"
    add(
        "preferences-desktop-wallpaper",
        "snow",
        rot(lift(flower, "petal"), 13)
        + scale(rot(lift(flower, "petal"), -14), 0.68)
        + bead(50, 51, 10, "gold"),
    )
    paper = (
        lift(
            "M16 72V31Q16 16 29 16Q33 24 38 16H47Q52 24 57 16H65Q70 24 75 16Q85 19 85 32V72Q85 84 73 84H28Q16 84 16 72Z",
            "paper",
        )
        + l("M17 32H84M17 50H84M17 67H84", "#d2c6b3")
        + l("M30 20V83", "#efac91")
        + l(
            "M33 52Q47 33 43 47T54 46Q54 51 68 46M31 68Q49 55 46 64T58 62",
            "#a69882",
            1.9,
        )
    )
    pencil = (
        lift("M44 18H56V80L50 94L44 80Z", "gold")
        + p("M44 80H56L50 94Z", "#edc58e")
        + p("M48 89H52L50 94Z", "#313233")
        + r(44, 13, 12, 11, 3, "ruby")
        + r(44, 22, 12, 5, 1, "metal")
        + r(51, 27, 4.6, 53, 0.4, "#db8414")
        + l("M47 28V78", "#fff6b7", 1.7)
    )
    add("knotes", "gold", paper + shift(rot(pencil, 31), 11, 1))
    ink = (
        lift(sq(15, 15, 70, 70), "paper")
        + l("M24 31C45 16 25 66 57 39S30 26 41 62S72 43 49 72", "#ffd12a", 8)
        + l("M25 18C69 32 8 34 27 46S65 14 51 42S18 55 41 67S62 52 74 58", "#ed1c62", 5)
    )
    brush = (
        lift("M44 54Q45 12 50 12T56 54L54 75H46Z", "blue")
        + p("M44 54H56L54 75H46Z", "metal")
        + p("M46 74Q55 70 55 80Q56 89 50 94Q50 90 46 85T46 74Z", "#4c2317")
        + l("M48 78Q50 83 51 87", "#d6984b", 1.3)
    )
    add("accessories-paint", "sun", ink + shift(rot(brush, 31), 17, 3))
    parcel = g(
        p("M34 4H66V34L58 28L50 34L42 28L34 34Z", "warm", "#63503a"), "", 0.48
    ) + l("M50 5V32", "#a59071", 0.8)
    parcel += g(
        l("M17 67H34M17 72H28", "#80684d" if not dark else "#f0dcb7", 2), "", 0.58
    )
    arrow = "M45 44H55Q58 44 58 47V63H66Q70 63 67 67L52 84Q50 86 48 84L33 67Q30 63 34 63H42V47Q42 44 45 44Z"
    add(
        "system-software-install",
        "box",
        parcel
        + shift(lift(arrow, ("metal" if dark else "iron") if mono else "leaf"), 15, 1),
    )
    todo = ""
    for y, c in [(31, "purple"), (69, "leaf")]:
        if mono:
            c = "glass" if dark else "ink"
        todo += (
            o(30, y, 14, "steel" if dark else "glass", "rim")
            + l(f"M23 {y}l6 7 12-18", "#827589", 5)
            + l(f"M23 {y - 1}l6 7 12-18", c, 4.8)
            + r(54, y - 3, 26, 6, 3, "metal" if dark else "#a7a6a9")
        )
    add("org.gnome.Todo org.kde.marknote-tasks", "snow", todo)
    add(
        "internet-chat",
        "green",
        lift(
            "M15 49Q15 22 40 22H60Q85 22 85 49Q85 66 74 72L79 82L60 77H40Q15 77 15 49Z",
            "apple",
        )
        + r(38, 41, 6, 7, 1, "#525e49")
        + r(56, 41, 6, 7, 1, "#525e49")
        + l("M34 54Q50 68 66 54", "#525e49", 4),
    )
    roads = (
        p("M3 49Q26 44 33 65T55 78V97H41Q3 97 3 61Z", "#81e4ef")
        + p("M62 3Q97 3 97 40V58L62 50Z", "pearl")
        + p("M63 58L94 69Q91 93 63 96Z", "gold")
        + p("M4 22L57 42V4H67V46L96 56V66L67 56V96H57V52L4 32Z", "#fffcf9")
    )
    add(
        "org.kde.marble.desktop",
        "green",
        roads
        + lift("M50 85C39 69 26 56 26 40A24 24 0 0 1 74 40C74 56 61 69 50 85Z", "ruby")
        + o(50, 40, 14, "hole", "rim"),
    )
    for terminal in [True, False]:
        d = (
            "M26 34L42 43L26 52M48 56H63"
            if terminal
            else "M16 57H25Q27 57 28 53L31 39Q33 31 35 40L39 63Q41 71 43 63L45 57H57Q60 57 61 51L64 32Q66 25 68 33L72 61Q74 67 76 60L78 56H84"
        )
        screen = p(sq(14, 14, 72, 72), "crt" if terminal else "scope", "iron", 2) + p(
            sq(15, 15, 70, 70), "shine"
        )
        if not terminal:
            screen += g(
                l(
                    "M19 31H81M16 50H84M19 69H81M31 19V81M50 16V84M69 19V81",
                    "#9cb7ff",
                    1.5,
                ),
                "",
                0.21,
            )
        else:
            screen += g(
                "".join(l(f"M21 {y}H79", "#76fc50", 1.3) for y in range(26, 78, 4)),
                "",
                0.045,
            )
        for w, v in [(16, 0.033), (12, 0.07), (9, 0.12), (6, 0.26), (3.5, 1)]:
            screen += g(l(d, "#6bff54" if terminal else "#5bd1ff", w), "", v)
        screen += g(l(d, "#f0fff3", 1.25), "", 0.58)
        add(
            "utilities-terminal" if terminal else "utilities-system-monitor",
            "coal",
            screen,
        )
    pole = r(46, 18, 8, 79, 1, "foil", "#4d4c52") + bead(50, 21, 6, "metal")
    sign = lift("M30 33H73Q78 33 78 38V48Q78 51 73 51H30L20 42Z", "#03452e") + l(
        "M31 35H72Q76 35 76 38V47Q76 49 72 49H31L24 42Z", "#76ff6c", 2
    )
    sign += l("M40 38.5L35 42L40 45.5M36 42H61", "#f0ffe1", 2.3) + bead(
        70, 42, 1.6, "metal"
    )
    add(
        "system-file-manager",
        "lake",
        pole + sign + shift(g(sign, "translate(100 0) scale(-1 1)"), 0, 25),
    )
    edge = "M25 15h3q4 8 8 0h9q4 8 8 0h10q4 8 8 0h4q10 0 10 10"
    outline = (
        edge
        + "q0 2 0 3q-8 4 0 8v9q-8 4 0 8v10q-8 4 0 8v4q0 10-10 10h-4q-4-8-8 0H53q-4-8-8 0H36q-4-8-8 0h-3q-10 0-10-10v-4q8-4 0-8V53q8-4 0-8V36q8-4 0-8v-3q0-10 10-10Z"
    )
    stamp = lift(outline, "glass") + r(25, 25, 50, 50, 8, "stamp", "rim")
    stamp += o(41, 40, 7, "paper") + p(
        "M25 58L36 49L43 54L55 40L75 60V67Q75 75 67 75H33Q25 75 25 67Z", "jade"
    )
    stamp += p("M25 62Q46 52 75 63V67Q75 75 67 75H33Q25 75 25 67Z", "ocean")
    stamp += g(
        l(
            "M14 59q9-5 18 0t18 0M14 65q9-5 18 0t18 0M14 71q9-5 18 0t18 0",
            "#183652",
            1.5,
        ),
        "",
        0.63,
    )
    stamp += g(
        o(68, 69, 19, "none", "#144460", 2)
        + o(68, 69, 15, "none", "#144460")
        + "".join(rot(l("M68 51V53", "#144460"), i, 68, 69) for i in range(0, 360, 10))
        + p("M56 68L76 60L70 78L65 71Z", "#144460"),
        "",
        0.76,
    )
    if mono:
        stamp += o(68, 69, 18, "none", "snow", 1.4) + p(
            "M56 68L76 60L70 78L65 71Z", "snow"
        )
    add("internet-mail", "blue", stamp)
    globe = o(48, 48, 33, "none", "#ffffff", 5) + l(
        "M20 31Q48 47 76 31M20 65Q48 49 76 65M47 15C29 15 29 81 47 81M49 15C66 15 66 81 49 81",
        "glass",
        5,
    )
    add(
        "internet-web-browser",
        "blue",
        globe
        + lift("M44 64L88 45L72 88L62 73L54 78L55 71Z", "snow")
        + p("M54 78L55 70L86 47L62 73Z", "#bfccde"),
    )
    orbit = g(l("M19 32A33 33 0 0 0 52 81", "ink" if mono else "peach", 6), "", 0.93)
    add(
        "firefox org.mozilla.firefox",
        "blue",
        globe
        + orbit
        + lift("M39 62L89 39L72 88L61 72L50 78L51 69Z", "glass")
        + p("M50 78L51 68L87 41L61 72Z", "#9cbbe3"),
    )
    wrench = lift(
        "M34 96L37 74Q12 64 14 40Q14 28 24 20Q29 16 29 24V46Q29 50 33 52L47 60Q50 62 53 60L67 52Q71 50 71 46V24Q71 16 76 20Q86 28 86 40Q88 64 63 74L66 96Q50 98 34 96Z",
        "metal",
    )
    add(
        "systemsettings",
        "tin",
        lift("M32 31L50 21L68 31V48L50 58L32 48Z", "foil")
        + p("M35 33L50 24L65 33V47L50 55L35 47Z", "grip", "rim")
        + wrench
        + l("M38 74Q50 79 62 74", "rim", 1.4)
        + l("M43 96Q50 81 59 96", "#959699", 1.3),
    )
    return icons


def extras():
    icons = {}

    def add(names, mat, body):
        for n in names.split():
            icons[n] = (mat, body)

    for n, colors in [
        (
            "google-chrome google-chrome-stable com.google.Chrome",
            ("ruby", "gold", "leaf"),
        ),
        ("org.chromium.Chromium chromium-browser chromium", ("lake", "blue", "ink")),
    ]:
        add(
            n,
            "snow",
            o(50, 51, 37, colors[2])
            + p("M18 32A37 37 0 0 1 84 36H50L36 56Z", colors[0])
            + p("M50 36H84A37 37 0 0 1 50 88L64 58Z", colors[1])
            + o(50, 51, 18, "snow")
            + bead(50, 51, 15, "blue"),
        )
    add(
        "spotify",
        "coal",
        bead(50, 50, 37, "leaf")
        + l("M24 40Q49 29 77 41M29 52Q50 44 71 53M33 63Q48 57 66 64", "#112a29", 5),
    )
    add(
        "vlc",
        "gray",
        lift("M14 77L28 68L43 17Q44 14 50 14T57 17L72 68L86 77L50 88Z", "copper")
        + p(
            "M39 31Q50 36 61 31L64 41Q50 46 36 41ZM33 51Q50 57 67 51L70 62Q50 69 30 62Z",
            "snow",
        ),
    )
    add(
        "org.telegram.desktop",
        "aqua",
        lift("M14 46L81 19L70 80L49 64L37 75L34 55Z", "glass")
        + p("M34 55L72 27L42 59L37 75Z", "#9ab6df"),
    )
    add(
        "git",
        "snow",
        lift(
            "M15 45L45 15Q50 10 55 15L85 45Q90 50 85 55L55 85Q50 90 45 85L15 55Q10 50 15 45Z",
            "ruby",
        )
        + l("M35 25L64 54M49 39V67", "snow", 5)
        + "".join(o(x, y, 5, "snow") for x, y in [(49, 39), (64, 54), (49, 67)]),
    )
    add(
        "org.kde.kweather",
        "blue",
        bead(66, 36, 22, "gold")
        + lift(
            "M25 76A16 16 0 0 1 26 44A22 22 0 0 1 69 46A15 15 0 0 1 69 76Z", "glass"
        ),
    )
    add(
        "org.kde.kwalletmanager",
        "leather",
        lift(sq(13, 24, 74, 54), "iron")
        + r(16, 26, 66, 44, 8, "gold")
        + r(18, 29, 64, 40, 6, "paper")
        + lift(sq(13, 34, 74, 44), "leather")
        + r(59, 46, 29, 18, 8, "key")
        + bead(69, 55, 5, "metal"),
    )
    add(
        "org.kde.filelight",
        "snow",
        o(50, 50, 36, "aqua")
        + p("M50 14A36 36 0 0 1 81 68L50 50Z", "rose")
        + p("M50 50L81 68A36 36 0 0 1 25 76Z", "gold")
        + o(50, 50, 24, "indigo", "#fff", 1.6)
        + p("M50 26A24 24 0 0 1 71 62L50 50Z", "peach", "#fff", 1)
        + l(
            "M50 14V26M14 50H26M25 76L33 67M50 74V86M71 62L81 68M71 38L81 32",
            "#fff",
            1.8,
        )
        + bead(50, 50, 10, "metal"),
    )
    add(
        "utilities-search",
        "blue",
        l("M59 59L81 81", "iron", 12)
        + o(42, 42, 29, "metal", "#686a77")
        + o(42, 42, 23, "lake", "iron", 2)
        + l("M27 37Q29 28 40 27", "#fff", 3),
    )
    add(
        "strawberry",
        "snow",
        lift("M50 85Q26 75 18 47C12 15 88 15 82 47Q74 75 50 85Z", "ruby")
        + p("M50 39L23 24L42 25L50 12L58 25L77 24Z", "leaf")
        + "".join(
            o(x, y, 1.7, "paper")
            for x, y in [(30, 43), (40, 56), (50, 43), (70, 43), (60, 56), (50, 69)]
        ),
    )
    return icons
