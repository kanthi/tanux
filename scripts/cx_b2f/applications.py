"""CX-B2F application miniatures, indexed by KDE icon name.

All artwork is drawn on the same 256-unit canvas as the original masters.
Panel silhouettes live separately so fine reflections never obscure a 16px mark.
"""

from functools import cache
from math import cos, radians, sin

from art import (
    b,
    bezel,
    c,
    document,
    e,
    fit,
    floor_shadow,
    g,
    glass_button,
    grad,
    line,
    p,
    rot,
    star,
    xy,
)

grad("mulberry", "fa9abd fe3064 c60a47 5d0639")
grad("plum", "d3b6ff 8759df 4824a1 220946")
grad("denim", "a5baff 5164eb 2539b3 121546")
grad("jade", "a7ffa2 36cf74 098346 033624")
grad("graphite", "616879 393e4c:1:17 1a1d2a:1:65 080913")
grad("ferrule", "252943 acb6c9 ffffff 9ba7bb 465068 1d2338 8892a6", "h")
grad("onyx", "c9cddb 616678:1:18 191d2d:1:50 080910:1:81 373948", "r28 16 85")
grad("opal", "fdffff e7eafa b6bfd6 757e93", "d")
grad("rose", "fff4fb ffaacb e32871 740240", "d")
grad("pen", "171732 4331ac 9c83f9 4c33ac 211255 150d32", "h")
grad("skyline", "352678 9467d6 f49acf ffe6e9")
grad("lake", "dacbfd 8377cf 393787 14163b")
grad(
    "foil", "b7c3d4 ffffff:1:13 adb0c0:1:34 545b6c:1:50 c7cde1:1:72 ffffff:1:90 7f8492"
)
grad("ice", "fff f5f6ff b3bbd6")
grad("note", "ffbddb ff3481 d81064 860444", "d")
grad("mintglass", "b8ffcc 43dc83 059c54 044531", "d")


def edge(path, fill, side="25283b", height=4):
    return xy(0, height, p(path, side, side, 2)) + p(path, fill, side, 1.8)


def pin(x, y, r=5):
    return c(x, y, r, "rim", "252637", 1.2) + line(
        f"M{x - r * 0.52} {y + r * 0.52}l{r} {-r}", "252637", 1.4
    )


def optical(x, y, r):
    body = bezel(0, 0, 88) + c(0, 0, 78, "darkmetal", "1a1c26", 2)
    for a in range(0, 360, 5):
        body += rot(a, 0, 0, line("M0 -76v6", "b9c6e2", 1.6, 0.69))
    body += c(0, 0, 67, "screen", "000", 2) + c(0, 0, 59, "lens", "7e8192", 2)
    body += c(0, 0, 45, "", "9297dd", 2, 0.35) + c(0, 0, 31, "080b1a", "0e0b22", 2)
    body += p("M-47 -19A51 51 0 0 1 41 -31Q-1 -40 -25 0Q-40 12 -47 -19", "glass")
    body += p("M-32 36Q0 51 34 18Q21 55 -13 46Z", "9c88ff", "", 1, 0.76)
    body += (
        e(-14, -22, 11, 7, "fff", "", 1, 0.86)
        + c(17, 20, 5, "f78bdc")
        + star(-55, -63, 0.72)
    )
    return g(f"translate({x} {y}) scale({r / 88:.5f})", body)


def brush(ink):
    body = edge(
        "M116 133C117 99 120 29 124 10Q128 0 132 10C137 41 140 95 140 133Z",
        "pen",
        "131527",
        2,
    )
    body += line("M124 32L121 121", "e6ddff", 1.6, 0.75)
    body += p("M116 121H140L145 173Q129 180 111 173Z", "ferrule", "252439", 1.5)
    for y in (124, 131, 166):
        body += b(
            114 - (y > 140) * 3, y, 28 + (y > 140) * 6, 4, 1.7, "metal", "34374d", 0.9
        )
    body += p(
        "M111 174Q128 179 145 174C161 216 124 218 127 241C118 232 87 212 111 174Z",
        "onyx",
        "13182b",
        1.5,
    )
    body += p(
        "M106 194C116 211 139 189 145 199C143 215 122 222 127 241Q102 218 106 194Z", ink
    )
    return body + line("M113 184Q103 206 119 220", "fff", 3, 0.68)


def krita():
    # Blend adjacent petals at the same hue on both sides of each radial seam.
    hues = [
        "e81938",
        "ff5c36",
        "ffd745",
        "87d84f",
        "19b572",
        "3085d5",
        "3641ce",
        "591dc1",
        "a226d4",
        "de119c",
    ]
    wheel = c(0, 0, 102, "ink", "24243c", 2)
    for i, hue in enumerate(hues):
        left = bytes.fromhex(hue)
        right = bytes.fromhex(hues[(i + 1) % len(hues)])
        colors = [
            bytes(round(a + (b - a) * step / 6) for a, b in zip(left, right)).hex()
            for step in range(7)
        ]
        for j in range(6):
            fill = grad(f"hue{i}_{j}", colors[j] + " " + colors[j + 1], "h")
            wheel += rot(
                i * 36 + j * 6,
                0,
                0,
                p("M0 0V-100A100 100 0 0 1 10.6 -99.44Z", fill, fill, 0.92),
            )
    wheel += c(0, 0, 101, "", "fff", 2, 0.66) + c(0, 0, 100, "glint", "", 1, 0.9)
    wheel += p("M-94 -27A98 98 0 0 1 95 -24Q-17 -55 -94 29Z", "glass", "", 1, 0.71)
    wheel += line("M-64 71Q-9 117 57 76", "fff", 2, 0.52)
    return (
        floor_shadow(227)
        + xy(116, 120, wheel)
        + star(49, 45, 0.76)
        + rot(39, 128, 128, xy(37, 0, brush("note")))
    )


def landscape():
    o = b(0, 0, 174, 132, 4, "skyline") + c(119, 52, 21, "fff2f7")
    o += p("M0 80L54 22L110 85L145 56L174 81V105H0Z", "56509d")
    o += p("M54 22L89 61L69 51L66 56L52 38L38 54L19 59Z", "fff2fc")
    o += p("M0 62L25 77L50 70L111 99L174 73V111H0Z", "22244a")
    o += b(0, 100, 174, 32, 2, "lake") + line(
        "M76 105H167M114 110H148M97 117H132M107 123H119", "ffe3f5", 2, 0.9
    )
    return o + p("M0 0H174V21L0 72Z", "silk", "", 1, 0.58)


def digikam():
    frame = b(20, 39, 196, 168, 4, "paper", "252838", 2) + xy(31, 50, landscape())
    return (
        floor_shadow(229)
        + rot(-13, 115, 116, frame)
        + rot(6, 102, 124, xy(8, -1, frame))
        + e(162, 207, 85, 25, "shadow")
        + optical(166, 161, 72)
    )


def spectacle():
    body = fit(128, 122, 212, xy(41, 51, landscape()))
    for i in range(4):
        body += rot(
            i * 90,
            128,
            124,
            line("M30 81V34H77", "181e2e", 16)
            + line("M30 81V34H77", "foil", 12)
            + line("M27 78V31H74", "fff", 1.6),
        )
    body += line("M128 32V62M128 184V215M35 124H63M193 124H222", "fff", 6)
    body += line("M128 32V62M128 184V215M35 124H63M193 124H222", "screen", 3)
    return (
        floor_shadow(228)
        + body
        + optical(128, 124, 56)
        + glass_button(211, 35, 15, "dd113c")
    )


def kolourpaint():
    picture = b(22, 40, 190, 167, 9, "steel", "212635", 2) + b(
        29, 47, 176, 153, 4, "paper", "34354b", 2
    )
    for y in range(65, 186, 16):
        for x in range(44, 191, 16):
            if ((y - 65 + x - 44) // 16) % 2 == 0:
                picture += b(x, y, 16, 16, 0, "cfd4e3")
    picture += line(
        "M57 157C49 64 118 39 101 121S142 75 147 110T166 140", "mulberry", 18
    )
    picture += line("M53 149Q63 85 85 84M104 153L127 121", "fff", 2, 0.6)
    return (
        floor_shadow(227)
        + rot(-8, 116, 128, picture)
        + rot(32, 128, 128, xy(48, -5, brush("mulberry")))
    )


def kdenlive():
    o = (
        floor_shadow(227)
        + b(23, 31, 209, 184, 15, "graphite", "0e111c", 2)
        + b(27, 35, 201, 176, 12, "", "fff", 1.6, 0.56)
    )
    o += b(40, 48, 97, 83, 5, "screen", "5a5d68", 2) + g(
        "translate(43 51) scale(.52 .58)", landscape()
    )
    o += b(143, 48, 73, 83, 4, "screen", "585e77", 1.5)
    for i, h in enumerate((21, 33, 55, 25, 44, 57, 36)):
        o += b(151 + i * 8, 92 - h / 2, 5, h, 2, "led")
    for i in range(22):
        o += line(f"M{44 + i * 8} 142v{6 if i % 3 else 10}", "f4f8ff", 2)
    for x, y, w, f in [
        (41, 158, 72, "denim"),
        (118, 158, 53, "mulberry"),
        (175, 158, 40, "plum"),
        (41, 181, 39, "jade"),
        (85, 181, 130, "denim"),
    ]:
        o += b(x, y, w, 16, 3, f, "fafbff", 0.9)
    o += line("M109 141V207", "fff", 2) + p(
        "M100 139H118L109 153Z", "binding", "fff", 1
    )
    return (
        o
        + edge(
            "M90 45Q90 37 98 41L162 80Q170 86 162 91L98 130Q90 134 90 126Z",
            "ice",
            "1b2242",
            3,
        )
        + star(92, 43, 0.57)
    )


def kruler():
    ruler = b(91, 0, 74, 252, 7, "metal", "252a39", 2) + b(
        94, 3, 68, 246, 5, "", "fff", 2, 0.7
    )
    for i in range(29):
        y = 14 + i * 8
        ruler += line(
            f"M93 {y}h{30 if i % 4 == 0 else 21 if i % 2 == 0 else 12}",
            "182035",
            3 if i % 4 == 0 else 2,
        )
    ruler += (
        c(144, 22, 9, "screen", "fff", 2)
        + line("M145 50V230", "34405a", 3, 0.8)
        + line("M148 50V230", "fff", 2, 0.85)
    )
    return floor_shadow(231) + rot(45, 128, 126, ruler) + star(195, 22, 0.6)


def record(x, y, r, silver=False):
    o = c(0, 0, 100, "foil" if silver else "record", "11131e", 2.1)
    for i in range(47, 98, 4):
        o += c(0, 0, i, "", "fff", 0.78, 0.18 if silver else 0.115)
    for a in [0, 180]:
        o += rot(
            a - 23,
            0,
            0,
            p(
                "M0 0L-36 -91Q-10 -104 26 -94Z",
                "glass",
                "",
                1,
                0.65 if silver else 0.34,
            ),
        )
        if silver:
            for i, color in enumerate(("ed508d", "aa61ff", "545de4", "5bce7d")):
                o += rot(
                    a + 29 + 7 * i, 0, 0, p("M0 0L-7 -98L7 -98Z", color, "", 1, 0.36)
                )
    o += (
        c(0, 0, 41, "metal" if silver else "mulberry", "101122", 2)
        + c(0, 0, 36, "", "fff", 1.3, 0.66)
        + c(0, 0, 13, "graphite", "fff", 2)
    )
    return g(f"translate({x} {y}) scale({r * 0.01})", o)


def elisa():
    note = "M112 165V53L222 30V169C221 205 154 219 154 183Q155 153 201 156V78L133 92V188C130 225 65 236 65 199Q66 166 112 165Z"
    return (
        floor_shadow(228)
        + record(112, 120, 100)
        + xy(0, 6, p(note, "530626", "1d122b", 4))
        + p(note, "note", "ffdaec", 2.5)
        + line(
            "M117 157V58L214 37M75 192Q81 174 110 174M163 180Q169 164 194 164",
            "fff",
            3,
            0.7,
        )
        + star(212, 34, 0.83)
    )


def k3b():
    flame = "M107 219C41 207 45 143 70 104Q74 126 91 133C118 101 92 64 132 9C131 57 189 78 161 130Q184 123 190 92C241 181 178 243 107 219Z"
    return (
        floor_shadow(231)
        + record(125, 131, 103, True)
        + xy(0, 4, p(flame, "550123", "25132b", 2, 0.45))
        + p(flame, grad("fire", "ff94d0 ff245d c2123c 75042e"), "770726", 1.8)
        + p("M131 36C158 78 161 82 137 112Q104 103 131 36", "glass")
        + p(
            "M127 216C83 211 75 178 84 150Q104 175 118 147Q136 121 129 94C169 127 146 165 180 144Q191 213 127 216",
            "rose",
            "fff",
            1.4,
        )
        + p("M131 213C114 197 120 178 138 151C134 178 167 194 131 213", "ivory")
        + star(45, 67, 0.7)
    )


def haruna():
    o = (
        floor_shadow(228)
        + b(22, 42, 212, 159, 23, "graphite", "191b28", 2)
        + b(26, 46, 204, 151, 19, "", "fff", 2, 0.6)
    )
    for x in range(36, 216, 24):
        for y in [55, 178]:
            o += b(x, y, 16, 11, 2, "metal", "05060a", 1.6)
    o += bezel(128, 122, 103) + glass_button(128, 122, 92, "7041c5")
    tri = "M104 72Q104 67 111 70L184 116Q194 122 184 128L111 174Q104 178 104 171Z"
    return (
        o
        + edge(tri, "ivory", "351060", 4)
        + line("M108 165V73L182 119", "fff", 2.4)
        + star(65, 48, 0.82)
    )


def kid3():
    tag = "M18 82Q18 70 29 70H156L222 125L156 181H29Q18 181 18 169Z"
    o = edge(tag, "denim", "151839") + line(
        "M29 75H154L215 125L154 176H29Q23 176 23 169V82Q23 75 29 75", "fff", 2, 0.74
    )
    o += p("M20 81Q21 71 30 71H154L190 102Q88 94 20 147Z", "glass", "", 1, 0.63)
    o += c(176, 125, 16, "chrome", "13152f", 2) + c(176, 125, 10, "screen")
    o += line("M176 126C193 67 248 63 248 111Q248 135 222 136", "1b1933", 9) + line(
        "M176 126C193 67 248 63 248 111Q248 135 222 136", "foil", 6
    )
    o += p(
        "M69 139V100L129 90V137C126 153 99 155 100 141Q101 129 118 130V108L80 114V146C79 162 50 166 51 151Q52 138 69 139Z",
        "ice",
        "171447",
        1.4,
    )
    return floor_shadow(202) + rot(-32, 128, 125, o)


def juk():
    # Rounded jukebox housing with a chromed arch and an illuminated grille.
    arch = "M33 215V110A95 95 0 0 1 223 110V215Z"
    o = floor_shadow(232) + p(arch, "binding", "252535", 2.5)
    for i, col in [(10, "metal"), (17, "ffbecb"), (24, "chrome")]:
        o += line(
            f"M{33 + i} 215V110A{95 - i} {95 - i} 0 0 1 {223 - i} 110V215", col, 6
        )
    o += p("M65 213V110A63 63 0 0 1 191 110V213Z", "screen", "171926", 2) + record(
        128, 111, 52
    )
    o += b(55, 104, 146, 32, 6, "metal", "131624", 2) + b(
        70, 110, 116, 19, 3, "graphite"
    )
    for i in range(9):
        o += b(76 + i * 12, 113, 8, 13, 2, "mulberry" if i == 4 else "sheet")
    for x in range(77, 185, 13):
        o += b(x, 146, 6, 63, 3, "metal")
    return (
        o
        + b(23, 207, 210, 21, 6, "foil", "191923", 2)
        + glass_button(128, 166, 25, "b50b30")
        + star(64, 52, 0.7)
    )


def kamoso():
    o = (
        floor_shadow(223)
        + b(57, 187, 142, 35, 12, "ink", "1e2237", 2)
        + b(83, 166, 90, 47, 9, "metal", "303344", 1.8)
    )
    o += b(14, 52, 228, 131, 49, "steel", "1c2131", 2) + b(
        20, 57, 216, 117, 45, "graphite", "fff", 1.7
    )
    for x in (38, 46, 210, 218):
        for y in range(104, 140, 8):
            o += c(x, y, 2.7, "080911", "565868", 0.65)
    o += c(209, 85, 8, "led", "141828", 2) + optical(126, 115, 88)
    return o + b(70, 215, 116, 5, 2, "chrome")


def kmail():
    o = (
        floor_shadow(207)
        + b(19, 50, 218, 153, 12, "ink", "191c29", 2)
        + b(19, 46, 218, 152, 12, "denim", "13183a", 2)
    )
    o += p(
        "M21 188L101 115L157 115L235 188Q235 198 222 198H35Q21 198 21 188Z",
        "denim",
        "233785",
        2,
    )
    o += line("M25 185L104 115M232 185L154 115", "f8f8ff", 2, 0.69)
    flap = "M20 58Q20 46 31 46H225Q236 46 236 58L140 136Q128 146 116 136Z"
    o += edge(flap, "paper", "1a205e", 5)
    o += line("M27 57Q27 51 34 51H221", "fff", 3)
    o += (
        e(130, 144, 54, 38, "shadow")
        + bezel(128, 134, 39)
        + glass_button(128, 134, 30, "c30f3d")
    )
    o += line("M118 121V147M138 121L119 136M126 131L139 147", "fff", 5)
    return o + star(103, 110, 0.5)


def kaddressbook():
    o = b(45, 28, 169, 201, 12, "ink", "1c2032", 2)
    for i, f in enumerate(("mulberry", "jade", "plum", "denim")):
        o += b(193, 36 + 45 * i, 37, 43, 7, f, "292d42", 2) + line(
            f"M210 {42 + i * 45}h12", "fff", 2, 0.72
        )
    o += b(40, 20, 169, 201, 12, "denim", "161e39", 2) + b(
        44, 24, 161, 193, 9, "", "fff", 1.7, 0.6
    )
    o += b(52, 21, 20, 198, 3, "spine") + line("M75 23V216", "111d48", 2)
    for y in (52, 81, 157, 186):
        o += c(57, y, 10, "ink", "fcfcff") + b(
            23, y - 6, 38, 12, 5, "foil", "1f2238", 1.6
        )
    o += c(139, 118, 61, "ink", "b8c1ff", 2) + c(139, 118, 57, "graphite")
    o += c(139, 97, 22, "sheet") + p(
        "M99 148C103 115 175 115 179 148Q139 189 99 148", "sheet"
    )
    return floor_shadow(235) + rot(-5, 128, 128, o) + star(71, 27, 0.63)


def kalarm():
    o = floor_shadow(234) + line(
        "M75 184L55 222M181 184L201 222M76 91L43 33M180 91L213 33", "1c202e", 18
    )
    o += line("M75 184L55 222M181 184L201 222M76 91L43 33M180 91L213 33", "metal", 13)
    o += b(121, 25, 14, 36, 4, "metal", "333849") + b(
        107, 20, 42, 13, 5, "foil", "26293c", 2
    )
    bell = (
        p("M16 49A42 37 0 0 1 100 49Z", "mulberry", "48122b", 2)
        + b(12, 46, 92, 10, 4, "foil", "342131", 1.5)
        + e(47, 26, 18, 6, "glass")
    )
    o += rot(-34, 58, 49, bell) + rot(34, 198, 49, xy(140, 0, bell))
    o += (
        c(128, 132, 95, "binding", "2e192b", 2)
        + bezel(128, 132, 86)
        + c(128, 132, 75, "paper", "252637", 2)
    )
    for i in range(12):
        o += rot(30 * i, 128, 132, line("M128 65V74", "ink", 5))
    return (
        o
        + line("M95 108L128 132L170 94", "171a24", 9)
        + line("M122 117L150 188", "bc1044", 2.7)
        + c(128, 132, 7, "ruby", "21202a", 1.5)
        + star(59, 80, 0.65)
    )


def arianna():
    half = p("M17 58Q77 30 128 64V219Q67 189 17 218Z", "plum", "252035", 2)
    half += p("M23 48Q81 22 128 60V212Q78 181 23 208Z", "foil", "303045", 1.8)
    half += p(
        "M30 36Q77 14 128 58V206Q81 168 30 195Z",
        grad("folio", "ebedf8 ffffff f8f9fc b0b5c8", "h"),
        "4a4e61",
        1.4,
    )
    for y in range(60, 167, 15):
        half += line(f"M46 {y}q31 -10 65 6", "757998", 3, 0.78)
    return (
        floor_shadow(222)
        + half
        + g("translate(256 0) scale(-1 1)", half)
        + edge("M161 37Q177 29 196 31V127L178 111L161 128Z", "binding", "651831", 2)
        + line("M165 39V114", "ffb8cf", 2, 0.7)
    )


def ktrip():
    ticket = "M28 53H228Q239 53 239 64V108A19 19 0 0 0 239 146V190Q239 201 228 201H28Q17 201 17 190V146A19 19 0 0 0 17 108V64Q17 53 28 53Z"
    o = (
        edge(ticket, "sheet", "30364e", 6)
        + b(35, 61, 187, 22, 3, "denim")
        + b(35, 178, 187, 13, 3, "denim")
    )
    for y in range(54, 197, 13):
        o += line(f"M173 {y}v6", "3c4054", 3)
    for i in range(12):
        o += line(f"M186 {96 + i * 6}h27", "ink", 1.8 + (i % 3))
    o += b(66, 91, 79, 67, 14, "graphite") + b(75, 99, 61, 31, 7, "ivory")
    o += line("M105 101V128M78 168L91 154M133 168L120 154", "graphite", 6)
    return floor_shadow(226) + rot(
        -17, 128, 128, o + c(82, 144, 6, "ivory") + c(129, 144, 6, "ivory")
    )


def ghostwriter():
    page = b(39, 25, 155, 190, 6, "steel", "191d32", 2) + b(
        35, 20, 155, 190, 6, "paper", "353b52", 2
    )
    page += line("M53 59H168M53 79H168M53 99H168M53 119H168M53 139H168", "9dacc3", 2)
    page += line("M48 176Q84 136 71 168T90 161T108 167Q113 159 121 168", "402ca3", 4)
    nib = p(
        "M116 98L92 158Q118 185 128 243Q137 185 164 158L140 98Z", "metal", "202437", 2
    )
    nib += (
        line("M128 235V159", "111528", 3)
        + c(128, 153, 7, "screen", "fff", 1)
        + line("M120 122L101 156L118 187", "fff", 2)
    )
    nib += (
        b(102, 19, 52, 110, 18, "pen", "17152b", 2)
        + b(98, 109, 60, 21, 4, "foil", "1c1e31", 2)
        + line("M109 94V39", "fff", 2, 0.6)
    )
    return (
        floor_shadow(227)
        + rot(-8, 110, 113, page)
        + rot(34, 128, 128, xy(45, -21, nib))
        + star(179, 103, 0.6)
    )


def kget():
    o = floor_shadow(226) + edge(
        "M16 182L57 122H199L240 182V214H16Z", "steel", "14192c", 5
    )
    o += b(16, 178, 224, 40, 6, "graphite", "111521", 1.8) + b(
        31, 187, 194, 17, 5, "screen", "6c7183"
    )
    o += b(36, 191, 141, 9, 3, "jade") + c(212, 196, 5, "led")
    path = "M95 18H161V91H206L128 175L50 91H95Z"
    return (
        o
        + edge(path, "mintglass", "053523", 6)
        + line("M100 23H156V96H193L128 166L62 96H100Z", "fff", 2.2, 0.8)
        + p("M96 20H160V64Q113 68 96 91Z", "glass")
        + star(99, 21, 0.81)
    )


def ksystemlog():
    o = (
        floor_shadow(229)
        + b(30, 23, 184, 199, 11, "ink", "141525", 2)
        + b(38, 29, 168, 187, 7, "metal", "f9fcff", 1)
    )
    o += (
        b(33, 20, 170, 188, 9, "graphite", "101529", 2)
        + line("M55 23V205", "111323", 4)
        + line("M59 24V205", "fff", 1, 0.55)
    )
    for y in (47, 64, 81, 98, 115, 132, 149):
        o += b(74, y, 9, 6, 2, "led" if y != 98 else "mulberry") + b(
            90, y, 103 - y % 31, 5, 2, "sheet"
        )
    o += bezel(173, 161, 65) + glass_button(173, 161, 54, "253356")
    wave = "M127 164H145L154 141L166 189L181 121L193 179L201 157H219"
    return o + line(wave, "0f1423", 9) + line(wave, "b4ffc8", 6) + star(135, 110, 0.69)


def keepassxc():
    # The key bow doubles as the safe's steel combination dial.
    o = (
        floor_shadow(225)
        + b(23, 23, 208, 196, 26, "darkmetal", "101523", 2)
        + b(23, 17, 208, 196, 26, "metal", "191929", 2)
    )
    o += b(33, 28, 188, 175, 19, "graphite", "fff", 2) + b(
        39, 34, 176, 163, 14, "jade", "111c25", 2
    )
    for y in (48, 134):
        o += b(26, y, 23, 46, 6, "metal", "17202d", 2) + line(
            f"M28 {y + 23}h19", "242539", 2
        )
    for x in (58, 195):
        for y in (50, 181):
            o += pin(x, y, 5)
    o += bezel(126, 116, 69) + c(126, 116, 58, "graphite", "111619", 2)
    for i in range(24):
        o += rot(i * 15, 126, 116, line("M126 63V69", "fff", 2.4, 0.9))
    key = "M110 107A19 19 0 1 1 132 120V154H108V142H119V133H110V123H119V120Q112 117 110 107Z"
    return (
        o
        + rot(38, 126, 116, p(key, "sheet", "0e1521", 1.5) + c(127, 100, 7, "ink"))
        + star(73, 70, 0.7)
    )


def kmines():
    o = (
        floor_shadow(224)
        + line("M157 84Q197 75 179 51Q164 27 204 29", "0f1120", 12)
        + line("M157 84Q197 75 179 51Q164 27 204 29", "rim", 7)
    )
    o += rot(
        29,
        118,
        140,
        b(91, 32, 54, 47, 7, "ferrule", "111624", 2)
        + b(86, 45, 64, 15, 3, "foil", "191623", 2),
    )
    o += c(114, 134, 94, "onyx", "161725", 2) + c(114, 134, 91, "", "fff", 1.3, 0.46)
    o += p(
        "M37 103Q68 31 154 58C182 73 111 76 73 114Q26 153 37 103", "glass", "", 1, 0.71
    )
    o += line("M90 213Q151 234 190 164", "868db5", 3, 0.7) + star(64, 70, 1.2)
    for i in range(8):
        o += rot(45 * i, 210, 37, line("M210 9V22", "dc1949", 5))
    return o + glass_button(210, 37, 11, "e90b32") + star(210, 37, 1.1)


def kpat():
    card = b(56, 34, 144, 193, 11, "rim", "171827", 2) + b(
        56, 30, 144, 193, 11, "paper", "393949", 2
    )
    spade = "M0 -46C-9 -30 -48 -13 -42 14Q-35 43 -6 23L-17 43H17L6 23Q35 43 42 14C48 -13 9 -30 0 -46Z"
    heart = "M0 44C-91 -22 -29 -62 0 -29C29 -62 91 -22 0 44Z"

    def face(suit, ink):
        small = g("scale(.22)", p(suit, ink))
        return (
            card
            + xy(128, 126, p(suit, ink))
            + xy(78, 53, small)
            + xy(178, 199, rot(180, 0, 0, small))
        )

    return (
        floor_shadow(235)
        + rot(-17, 128, 177, xy(-18, -10, face(spade, "graphite")))
        + rot(13, 128, 177, xy(20, -12, face(heart, "mulberry")))
    )


def kalzium():
    o = floor_shadow(227) + glass_button(128, 122, 45, "c30b43")
    for i, (ink, angle) in enumerate([("3545c2", 215), ("1b9942", 66), ("733bcc", 92)]):
        orbit = e(128, 122, 114, 43, "", "131834", 9) + e(
            128, 122, 114, 43, "", "chrome", 6
        )
        t = radians(angle)
        orbit += glass_button(128 + 114 * cos(t), 122 + 43 * sin(t), 17, ink)
        o += rot(60 * i, 128, 122, orbit)
    return o + star(101, 92, 0.85)


def kstars():
    o = floor_shadow(231)
    for x, y in ((123, 213), (62, 228), (195, 228)):
        o += line(f"M126 116L{x} {y}", "101423", 14) + line(
            f"M126 116L{x} {y}", "chrome", 10
        )
        o += b(x - 8, y - 9, 16, 12, 3, "graphite", "111620", 1)
    o += bezel(125, 128, 23) + c(125, 128, 12, "binding")
    tube = b(18, 86, 66, 26, 4, "foil", "191d35", 2) + b(
        28, 82, 31, 32, 3, "darkmetal", "1a1c2a", 2
    )
    tube += b(59, 75, 84, 46, 4, "foil", "1a2235", 2) + b(
        92,
        64,
        125,
        68,
        8,
        grad("scope", "301968 9477ff c6bbff 6d4de1 342373 1b173e"),
        "0b1030",
        2,
    )
    for x in (92, 187):
        tube += b(x, 62, 14, 72, 4, "foil", "1e1731", 2)
    tube += (
        e(215, 98, 15, 34, "ink", "fff", 1)
        + e(217, 98, 10, 28, "lens", "121725", 1.5)
        + e(220, 88, 3, 11, "glass")
    )
    return (
        o
        + rot(-26, 124, 98, tube)
        + p("M50 17L57 40L81 47L57 53L50 76L42 53L20 47L42 40Z", "foil", "24283a", 2)
        + star(49, 46, 1.45)
        + star(174, 39, 0.86)
    )


def ktimer():
    o = floor_shadow(228)
    for x in (52, 190):
        o += b(x, 31, 14, 187, 3, "ferrule", "161922", 1.7)
    half = p(
        "M71 38H185Q186 90 140 114L135 127H121L116 114Q70 90 71 38Z",
        "opal",
        "27293b",
        2,
    )
    half += line("M78 46Q82 82 108 97", "fff", 4, 0.92)
    o += half + g("translate(0 254) scale(1 -1)", half)
    o += p("M90 76H166Q158 90 134 111L128 124L121 111Q97 92 90 76Z", "plum", "542e8d")
    o += line("M128 121V165", "773acc", 3) + p(
        "M78 211Q97 190 128 165Q161 191 178 211Z", "plum", "361572", 1.4
    )
    for x, y in [(132, 147), (124, 152), (133, 160), (136, 165)]:
        o += c(x, y, 1.8, "5f2bb1")
    for y in (22, 208):
        o += b(35, y, 186, 21, 7, "foil", "202132", 2) + b(
            39, y + 2, 178, 4, 2, "fff", "", 1, 0.84
        )
    return o + star(53, 25, 0.74)


def yakuake():
    o = floor_shadow(223) + b(18, 27, 220, 166, 11, "graphite", "0e1119", 2)
    o += b(24, 34, 208, 153, 6, "screen", "929aae", 1.5)
    for y in range(42, 182, 5):
        o += line(f"M28 {y}H226", "67698c", 1, 0.21)
    o += b(13, 22, 230, 22, 6, "foil", "272c42", 2)
    for x in range(103, 157, 6):
        o += b(x, 28, 2, 11, 1, "ink")
    o += line("M66 79L96 103L66 127M116 127H158", "8766ff", 16, 0.3) + line(
        "M66 79L96 103L66 127M116 127H158", "bcaaff", 10
    )
    o += p("M27 46H229V75Q127 59 27 117Z", "glass", "", 1, 0.43)
    return (
        o
        + edge("M109 154H147V180H186L128 225L70 180H109Z", "plum", "1b1037", 4)
        + line("M114 159H142M85 185H111M145 185H171", "fff", 2, 0.77)
    )


def boxes():
    def cube(x, y, color):
        body = p("M0 -56L55 -29V30L0 59L-55 30V-29Z", color, "171b2b", 2)
        body += p("M-54 -28L0 -55L54 -28L0 0Z", "glass")
        body += p("M0 0L54 -28V29L0 58Z", "10132a", "", 1, 0.39)
        return xy(
            x,
            y,
            body
            + line("M-52 -28L0 0L52 -28M0 0V56", "fff", 2, 0.82)
            + line("M-50 -24V26L-5 50", "fff", 1.2, 0.57),
        )

    return (
        floor_shadow(231)
        + cube(128, 73, "plum")
        + cube(72, 164, "denim")
        + cube(184, 164, "jade")
        + star(76, 50, 0.74)
        + star(134, 148, 0.6)
    )


def thunderbird():
    # A curled wing cradles the envelope.
    o = floor_shadow(229) + c(128, 124, 103, "denim", "121644", 2)
    o += p("M34 117Q48 41 123 29Q186 23 214 80Q169 51 138 79L96 148Z", "glass")
    o += b(53, 83, 149, 103, 9, "paper", "13194f", 2)
    o += line("M56 179L115 130M200 179L142 130", "8693c5", 2)
    o += edge(
        "M54 91Q54 83 61 83H194Q201 83 201 91L136 142Q127 149 119 142Z",
        "ice",
        "6872a2",
        3,
    )
    o += edge(
        "M19 81C42 172 122 224 206 159Q194 191 170 196Q195 198 216 180Q183 231 123 224Q64 219 46 179L34 193Q9 153 19 81Z",
        "denim",
        "161c4c",
        3,
    )
    o += p("M30 131Q79 219 171 190Q133 215 72 183L84 199Q47 186 30 131Z", "glass")
    o += edge(
        "M21 94Q35 19 105 24L87 33Q141 33 158 76L125 70Q102 94 74 88Q60 112 74 140Q38 128 21 94Z",
        "denim",
        "181a57",
        2,
    )
    o += p("M30 84Q46 37 92 38Q69 40 62 64Z", "glass")
    return (
        o
        + p("M121 61Q150 54 158 77L113 73Z", "foil", "262645", 1.5)
        + c(101, 61, 9, "ink", "fff", 2)
        + c(103, 58, 3, "fff")
        + star(163, 29, 0.67)
    )


def gimp():
    # Silver face, graphite nose and a paintbrush held in the smile.
    shape = "M45 147Q78 133 77 61Q166 108 219 32Q246 165 169 189Q88 210 45 147Z"
    o = floor_shadow(218) + edge(shape, "steel", "292c39", 3)
    o += p("M86 76Q170 110 216 48L209 84Q154 138 86 76Z", "glass")
    for x, y, r in ((88, 123, 24), (128, 117, 32)):
        o += (
            c(x, y, r, "paper", "222639", 2)
            + c(x - 7, y + 2, r * 0.51, "onyx", "101321", 1)
            + c(x - 10, y - 2, r * 0.16, "fff")
        )
    o += e(60, 157, 41, 30, "onyx", "171823", 2) + e(49, 145, 14, 6, "glass")
    o += line("M106 169Q148 181 176 143", "1a1a23", 4) + line(
        "M161 143Q179 139 184 152", "212332", 3
    )
    o += g(
        "translate(150 165) rotate(-57) scale(.51) translate(-128 -27)", brush("note")
    )
    return o + line("M131 172Q149 170 157 163", "191d28", 5)


# Short names and desktop IDs are explicit because several applications use
# IDs unrelated to the executable. Keep small and large lookups in lockstep.
APPS = {
    "krita": (krita, "org.kde.krita"),
    "digikam": (digikam, "org.kde.digikam"),
    "kdenlive": (kdenlive, "org.kde.kdenlive"),
    "kolourpaint": (kolourpaint, "org.kde.kolourpaint"),
    "spectacle": (spectacle, "org.kde.spectacle"),
    "kruler": (kruler, "org.kde.kruler"),
    "elisa": (elisa, "org.kde.elisa"),
    "k3b": (k3b, "org.kde.k3b"),
    "haruna": (haruna, "org.kde.haruna"),
    "kid3": (kid3, "org.kde.kid3 kid3-qt org.kde.kid3-qt"),
    "juk": (juk, "org.kde.juk"),
    "kamoso": (kamoso, "org.kde.kamoso"),
    "kmail": (kmail, "kmail2 org.kde.kmail org.kde.kmail2"),
    "kaddressbook": (kaddressbook, "org.kde.kaddressbook"),
    "kalarm": (kalarm, "org.kde.kalarm"),
    "arianna": (arianna, "org.kde.arianna"),
    "ktrip": (ktrip, "org.kde.ktrip"),
    "ghostwriter": (ghostwriter, "org.kde.ghostwriter"),
    "kget": (kget, "org.kde.kget"),
    "ksystemlog": (ksystemlog, "org.kde.ksystemlog"),
    "keepassxc": (keepassxc, "org.keepassxc.KeePassXC"),
    "kmines": (kmines, "org.kde.kmines"),
    "kpat": (kpat, "kpatience org.kde.kpat"),
    "kalzium": (kalzium, "org.kde.kalzium"),
    "kstars": (kstars, "org.kde.kstars"),
    "ktimer": (ktimer, "org.kde.ktimer"),
    "yakuake": (yakuake, "org.kde.yakuake"),
    "gnome-boxes": (boxes, "org.gnome.Boxes"),
    "thunderbird": (thunderbird, "net.thunderbird.Thunderbird org.mozilla.Thunderbird"),
    "gimp": (gimp, "org.gimp.GIMP"),
}
NAMES = {
    name: key for key, (_, aliases) in APPS.items() for name in (key, *aliases.split())
}


@cache
def artwork(name):
    return document(APPS[name][0]())


def paths():
    return {
        f"{size}/apps/{name}{suffix}.svg"
        for size in ("scalable", "16x16", "22x22", "small/16", "small/22")
        for suffix in (("", "-symbolic") if not size.startswith("small/") else ("",))
        for name in NAMES
    }


def stroke(d, width=2):
    return f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{width}"/>'


def solid(d, opacity=1):
    return (
        f'<path d="{d}" fill="currentColor" fill-rule="evenodd" opacity="{opacity}"/>'
    )


def ring(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="2"/>'


SYMBOLS = {
    "kstars": stroke("M2 14L18 4L21 10L5 17M7 12L9 15M12 14L7 22M12 14L17 22")
    + solid("M5 1L6 4L9 5L6 6L5 9L4 6L1 5L4 4Z"),
    "ktimer": stroke(
        "M5 2H19M5 22H19M7 3C7 10 9 9 12 12Q17 15 17 21M17 3Q17 9 12 12Q7 15 7 21"
    )
    + solid("M7 21L12 15L17 21Z"),
    "yakuake": stroke("M2 3H22V17H2ZM7 7L10 10L7 13M13 13H17M8 20L12 23L16 20"),
    "gnome-boxes": solid(
        "M12 1L17 4V10L12 13L7 10V4ZM6 11L11 14V20L6 23L1 20V14ZM18 11L23 14V20L18 23L13 20V14Z"
    ),
    "thunderbird": stroke("M4 9L12 15L20 9M20 9V17H10")
    + solid("M22 8Q14 -4 5 5Q-2 12 4 20L5 18Q9 24 19 20C6 20 4 8 11 7L9 5Q15 3 22 8Z"),
    "gimp": solid(
        "M1 15Q8 14 8 6Q17 10 22 3C24 20 12 23 1 15ZM10 13A2 2 0 1 0 14 13A2 2 0 1 0 10 13Z"
    )
    + stroke("M15 16L22 21", 2.5),
    "krita": stroke("M21 11A9.5 9.5 0 1 1 13 3")
    + solid("M8 15L20 2Q23 0 22 4L12 17ZM7 16Q16 19 5 22H2Q5 21 5 18Z"),
    "digikam": stroke("M9 18H2V4H20V8M3 14L8 9L11 12")
    + ring(16, 15, 6)
    + ring(16, 15, 2),
    "kdenlive": solid("M2 2H22V22H2ZM8 5V14L16 9.5ZM5 16V19H11V16ZM13 16V19H19V16Z"),
    "kolourpaint": stroke("M15 4H3V21H20V13M6 14Q5 6 10 10")
    + solid("M11 14L20 2L23 5L14 16Q14 19 8 18Z"),
    "spectacle": stroke("M2 8V3H7M17 3H22V8M22 16V21H17M7 21H2V16")
    + ring(12, 12, 6)
    + ring(12, 12, 1.65),
    "kruler": stroke("M2 16L16 2L22 8L8 22ZM6 12L9 15M10 8L12 10M14 4L17 7"),
    "elisa": solid("M9 5L21 2V16A4 3.5 0 1 1 18 12.6V7L12 8.5V18.5A4 3.5 0 1 1 9 15Z")
    + stroke("M6 5Q0 8 3 15"),
    "k3b": solid(
        "M12 1C11 8 4 9 5 15Q2 14 3 10C-4 28 28 27 21 8L18 13Q18 7 12 1ZM12 11Q7 17 12 21Q17 18 12 11Z"
    ),
    "haruna": ring(12, 12, 10) + solid("M9 6L18 12L9 18Z"),
    "kid3": stroke("M2 10L10 2H21V13L13 21L2 10ZM10 11L14 7L15 11")
    + solid("M7 13A3 3 0 1 0 13 13A3 3 0 1 0 7 13ZM16 4H19V7H16Z"),
    "juk": stroke("M3 21V11A9 9 0 0 1 21 11V21ZM4 12H20M6 21V16M12 21V16M17 21V16")
    + ring(12, 10, 4),
    "kamoso": ring(12, 10, 8) + ring(12, 10, 4) + stroke("M5 21H19"),
    "kmail": stroke("M2 5H22V20H2ZM2 6L9 12M15 12L22 6")
    + solid("M8 13A4 4 0 1 0 16 13A4 4 0 1 0 8 13Z"),
    "kaddressbook": stroke("M5 2H20V22H5ZM2 7H6M2 16H6")
    + solid("M10 9A3 3 0 1 0 16 9A3 3 0 1 0 10 9ZM8 18C8 12 18 12 18 18Z"),
    "kalarm": ring(12, 13, 8)
    + stroke("M12 8V13L15 15M2 6L6 2M18 2L22 6M5 22L7 20M19 22L17 20"),
    "arianna": stroke("M2 5Q7 3 12 6Q17 3 22 5V20Q17 18 12 21Q7 18 2 20ZM12 6V20")
    + solid("M15 5H19V14L17 12L15 14Z"),
    "ktrip": stroke(
        "M2 5H22V10A2 2 0 0 0 22 14V19H2V14A2 2 0 0 0 2 10ZM16 6V9M16 15V18"
    )
    + solid("M6 8H13V15H6ZM8 10V12H11V10Z"),
    "ghostwriter": stroke("M3 21L5 10L14 5L19 10L14 19ZM3 21L10 14")
    + solid("M14 5L18 1L23 6L19 10ZM9 13A2 2 0 1 0 13 13A2 2 0 1 0 9 13Z"),
    "kget": solid("M9 2H15V10H20L12 18L4 10H9Z") + stroke("M3 17V21H21V17"),
    "ksystemlog": stroke(
        "M12 21H3V3H19V8M7 7H14M7 11H10M7 15H8M13 16H15L17 12L19 18L20 16H22", 1.8
    )
    + ring(17, 16, 6),
    "keepassxc": stroke("M3 3H21V21H3ZM6 17L12 11M8 15L10 17") + ring(14, 10, 3.5),
    "kmines": solid("M2 14A8 8 0 1 0 18 14A8 8 0 1 0 2 14ZM5 13Q5 9 10 9V11Q7 11 7 14Z")
    + stroke("M12 7Q12 2 16 4M20 2V8M17 5H23"),
    "kpat": stroke("M8 6H21V22H8ZM4 17L2 3L14 2")
    + solid("M14.5 18C5 11 12 8 14.5 11C17 8 24 11 14.5 18Z"),
    "kalzium": "".join(
        f'<ellipse transform="rotate({angle} 12 12)" cx="12" cy="12" rx="10.5" ry="4.5" stroke="currentColor" fill="none" stroke-width="1.6"/>'
        for angle in (0, 60, 120)
    )
    + ring(12, 12, 0.8),
}
