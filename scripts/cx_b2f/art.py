"""Vector forms shared by the CX-B2F icon families. All coordinates use a 256 unit grid."""

import colorsys
import json
import re
from functools import cache
from pathlib import Path

import catalog as ip

MASTERS = Path(__file__).parent / "masters"
defs = {}


def grad(k, s, mode="v"):
    stops = s.split()

    def stop(i, v):
        parts = v.split(":")
        c = parts[0]
        a = parts[1] if len(parts) > 1 else 1
        n = parts[2] if len(parts) > 2 else round(100 * i / (len(stops) - 1), 3)
        return f'<stop offset="{n}%" stop-color="#{c}" stop-opacity="{a}"/>'

    if mode.startswith("r"):
        x, y, r = mode[1:].split()
        g, t = "radialGradient", f'cx="{x}%" cy="{y}%" r="{r}%"'
    else:
        g = "linearGradient"
        t = {
            "h": 'x2="100%" y2="0%"',
            "v": 'x2="0%" y2="100%"',
            "d": 'x2="100%" y2="100%"',
            "a": 'x1="100%" x2="0%" y2="100%"',
        }[mode]
    defs[k] = (
        f'<{g} id="{k}" {t}>'
        + "".join(stop(i, v) for i, v in enumerate(stops))
        + f"</{g}>"
    )
    return k


def col(k):
    return (
        "none"
        if not k
        else f"url(#{k})"
        if k in defs
        else k
        if k.startswith(("#", "url("))
        else "#" + k
    )


def obj(tag, f, s="", w=1, a=1):
    b = f' stroke="{col(s)}" stroke-width="{w}"' if s else ""
    return f'<{tag} fill="{col(f)}"{b} opacity="{a}"/>'


def p(d, *args):
    return obj('path d="' + d + '"', *args)


def line(d, s, w=1, a=1):
    return p(d, "", s, w, a)


def e(x, y, w, h, *args):
    return obj(f'ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}"', *args)


def c(x, y, r, *args):
    return e(x, y, r, r, *args)


def b(x, y, w, h, r, *args):
    return obj(f'rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"', *args)


def g(t, body, a=1):
    return f'<g transform="{t}" opacity="{a}">{body}</g>'


def rot(deg, x, y, body):
    return g(f"rotate({deg} {x} {y})", body)


def xy(x, y, body, a=1):
    return g(f"translate({x} {y})", body, a)


def blur(rad, body, a=1):
    k = "blur" + str(rad).replace(".", "_")
    defs[k] = (
        f'<filter id="{k}" x="-50%" y="-50%" width="200%" height="200%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="{rad}"/></filter>'
    )
    return f'<g filter="url(#{k})" opacity="{a}">{body}</g>'


def clip(k, m, body):
    defs[k] = f'<clipPath id="{k}">{m}</clipPath>'
    return f'<g clip-path="url(#{k})">{body}</g>'


grad("shadow", "0a172c:.52 0b233e:.24 0c233d:0", "r50 50 50")
grad("soft", "ffffff:.92 ffffff:.22 ffffff:0")
grad("glass", "ffffff:.84 ffffff:.28:57 ffffff:.14")
grad(
    "chrome",
    "fafbff ffffff:1:8 bcc6d0:1:25 67727c:1:48 38434e:1:52 9da6af:1:70 f5f8fa:1:89 82898f",
    "d",
)
grad("rim", "667481 fafcff:1:11 b0b9c2:1:27 464d5b:1:51 919dac:1:70 ffffff:1:84 879098")
grad("metal", "596470 c1ccd7 f9fcfd b3c1cc 6f7884 959ea9 f4f8fc a8b5c0 55606d", "h")
grad("ivory", "ffffff f8fbfe e3e9ef c3cbd4")
grad("red", "ffcb80 ff5141 f71508 aa0403 71000e", "r35 23 77")
grad("sea", "b3ffff 29ddff 018ee7 005bc2 002d73", "r48 90 84")


def floor_shadow(y=229, w=117, h=13):
    return e(128, y, w, h, "shadow", "", 1, 0.78)


grad("glint", "ffffff:1 ffffff:.24 ffffff:0", "r50 50 50")


def bezel(x, y, r):
    return (
        c(x, y, r, "rim", "43505c", 1.7)
        + c(x, y, r - 2, "chrome", "ffffff", 1)
        + c(x, y, r - 6, "rim", "738290", 1)
        + c(x, y, r - 10, "24344d", "efffff", 1.4)
    )


def star(x, y, a):
    return g(
        f"translate({x} {y}) scale({a})",
        c(0, 0, 22, "glint")
        + p("M0 -14Q1 -1 17 0Q1 1 0 14Q-1 1 -17 0Q-1 -1 0 -14", "fff"),
    )


grad("screen", "31364b 151930 080a12", "d")
grad("steel", "fefeff d0d5e0:1:22 8a91a3:1:47 f6f8ff:1:66 a9adba:1:91 777d90", "d")
grad("darkmetal", "131521 424656 222733 111421 434958 1b1e2a", "h")
grad("sheet", "ffffff fefeff e2e4ef c2c7d5")
grad("ink", "60677c 313546 121423")
grad("binding", "ff9bac f83c52:1:12 cf102a:1:34 990422:1:75 65021b")
grad("ruby", "fff3fa ff5084 b81135 6b0315", "r34 21 80")
grad("led", "e9ffcf 6cf586 11902f", "r36 28 72")
grad("violet", "fceeff b799ff 714bc3 351c71", "r44 81 80")
grad(
    "lens", "dec7ff 79357c:1:21 29326e:1:45 171931:1:61 08070f:1:84 414c6b", "r48 82 78"
)
grad("paper", "ffffff f0f1f9:1:75 c9cbdc", "d")
grad("spine", "151537 423281 958ed9 4c438f 232353", "h")
grad("silk", "ffffff:.85 ffffff:.36:45 ffffff:0", "d")
grad("record", "596475 202436 0e111f 333d53 101526 303643 090d16", "d")


def document(content):
    used = sorted(set(re.findall(r"url\(#(.*?)\)", content)))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" stroke-linecap="round" stroke-linejoin="round">\n<defs>\n'
        + "\n".join(defs[n] for n in used)
        + "</defs>\n"
        + content
        + "</svg>\n"
    )


@cache
def master(name):
    return (MASTERS / (name + ".svg")).read_text()


def fit(x, y, size, body):
    return g(f"translate({x} {y}) scale({size / 256:.5f}) translate(-128 -128)", body)


def pig(color, t):
    return ip.tint("#" + color, 255 if t > 0 else 0, abs(t))[1:]


def enamel(color):
    return grad(
        "enamel" + color,
        " ".join(pig(color, k) for k in (0.82, 0.4, 0, -0.27, -0.56)),
        "r44 84 81",
    )


def accent(name, cat):
    color = ip.hue(name, cat)[1:]
    h, _luma, s = colorsys.rgb_to_hls(*(x / 255 for x in bytes.fromhex(color)))
    if 8 < h * 360 < 70:
        h = 0.965
    if 150 < h * 360 < 215:
        h = 0.645
    return "".join(
        f"{round(v * 255):02x}"
        for v in colorsys.hls_to_rgb(h, 0.48, min(0.78, max(0.44, s)))
    )


def mark(body, x, y, width, color):
    return g(
        f"translate({x - width / 2} {y - width / 2}) scale({width / 24:.4f})",
        body.replace("currentColor", col(color)),
    )


def inset(body, x, y, width, ink="ink"):
    return mark(body, x, y + 2, width, "fff") + mark(body, x, y, width, ink)


def glass_button(x, y, r, color):
    return (
        c(x, y, r, enamel(color), pig(color, -0.63), 1.8)
        + c(x, y, r - 2, "", "fff", 1.6, 0.63)
        + e(x, y - r * 0.48, r * 0.79, r * 0.42, "glass", "", 1, 0.85)
        + e(x, y + r * 0.73, r * 0.44, r * 0.09, "fff", "", 1, 0.28)
    )


def emblem(body, color):
    return (
        floor_shadow(234, 99, 12)
        + bezel(128, 126, 109)
        + glass_button(128, 126, 97, color)
        + mark(body, 128, 130, 139, pig(color, -0.61))
        + mark(body, 128, 126, 139, "ivory")
        + star(61, 48, 0.77)
    )


def folder(name):
    src = master("files")
    start = src.index('<g transform="translate(0 0)"')
    end = src.index('<path d="M30 91H223"')
    symbol = ""
    if name != "folder":
        raw = ip.glyph("places", name)
        shape = re.match(
            r'.*?<g transform="translate\([^"]+">(.+)</g>\s*$', raw, re.DOTALL
        )[1]
        if name == "folder-projects":
            shape = '<g fill="currentColor"><path d="M2 2H22V7H2Z"/><path d="M3 9H8V21H3ZM10 9H15V16H10ZM17 9H22V19H17Z" opacity=".84"/></g>'
        symbol = inset(shape, 128, 148, 92, "303747")
    return src[:start] + symbol + src[end:]


def home():
    o = floor_shadow(222, 122, 17)
    o += b(171, 44, 30, 74, 2, "steel", "45485b", 2) + b(
        167, 37, 38, 12, 2, "ink", "172238", 2
    )
    o += p("M44 113L128 48L212 113V215H44Z", "sheet", "474c65", 2)
    for y in range(143, 211, 12):
        o += line(f"M46 {y}H210", "a6abba", 1.5, 0.6)
    o += line("M44 137L128 65L212 137", "303246", 14, 0.24)
    o += p("M12 118L128 17L244 118L228 137L128 50L28 137Z", "binding", "7c0a25", 2.2)
    o += line("M17 118L128 22L239 118", "ffb5c8", 3) + line(
        "M25 129L128 40L231 129", "ff8393", 1.4
    )
    o += (
        bezel(128, 99, 20)
        + c(128, 99, 12, "violet")
        + b(103, 137, 50, 78, 2, "ink", "fff", 4)
        + b(110, 145, 36, 46, 2, "screen", "777b84", 2)
        + c(142, 180, 4, "chrome")
    )
    for x in (56, 164):
        o += b(x, 145, 36, 40, 2, "violet", "505365", 2) + line(
            f"M{x + 18} 146v38M{x} 164h36", "fff", 4
        )
    return o + b(34, 212, 188, 11, 3, "rim", "5d6377", 1.4)


def trash(full):
    o = floor_shadow(225, 101, 13) + e(128, 65, 86, 24, "darkmetal", "434859", 2)
    if full:
        for x, y, k in [(63, 36, "paper"), (117, 26, "binding"), (142, 38, "violet")]:
            o += xy(
                x,
                y,
                p("M0 58L6 12L39 0L56 18L53 61Z", k, "39415a", 2)
                + p("M6 12L30 17L39 0L29 37Z", "fff", "", 1, 0.6),
            )
    shape = "M43 66Q128 106 213 66L191 209C185 234 71 234 65 209Z"
    o += p(shape, "metal", "454960", 2)
    for x in range(-4, 5):
        o += line(
            f"M{128 + x * 16} {108 - x * x * 0.84}L{128 + x * 13} {208 - x * x * 0.73}",
            "313545",
            7,
            0.8,
        )
        o += line(
            f"M{131 + x * 16} {108 - x * x * 0.84}L{131 + x * 13} {208 - x * x * 0.73}",
            "fff",
            2,
            0.8,
        )
    o += line("M65 209C71 234 185 234 191 209", "ink", 6) + line(
        "M65 207C71 232 185 232 191 207", "steel", 4
    )
    return o + p(
        "M39 62C39 92 217 92 217 62V75C217 106 39 106 39 75Z", "rim", "555d75", 2
    )


def clock():
    o = (
        floor_shadow(233, 106, 14)
        + bezel(128, 125, 110)
        + c(128, 125, 97, "paper", "111729", 3)
    )
    for j in range(60):
        height, width = (14, 6) if j % 5 == 0 else (6, 2)
        o += rot(j * 6, 128, 125, line(f"M128 35v{height}", "ink", width))
    o += line("M85 96L128 125L186 76", "252936", 10) + rot(
        164, 128, 125, line("M128 45V146", "d2193a", 3.4)
    )
    return (
        o
        + c(128, 125, 10, "rim", "191f31", 2)
        + c(128, 125, 6, "ruby")
        + p("M39 99A93 93 0 0 1 217 99Q161 133 39 99Z", "glass", "", 1, 0.68)
    )


def camera():
    o = (
        floor_shadow(211, 120, 17)
        + b(40, 45, 40, 20, 6, "metal", "171928", 2)
        + b(74, 36, 91, 44, 12, "ink", "101325", 2)
    )
    o += b(17, 57, 222, 154, 19, "metal", "222637", 2) + b(
        19, 94, 218, 99, 6, "darkmetal", "111622", 2
    )
    o += (
        b(160, 66, 57, 19, 4, "ink")
        + b(164, 70, 49, 11, 2, "fff")
        + c(41, 76, 7, "ruby", "fff", 1.5)
    )
    for x in (32, 39, 46):
        o += line(f"M{x} 110V179", "828597", 2.2, 0.62)
    o += (
        e(131, 152, 91, 77, "shadow")
        + bezel(132, 141, 80)
        + c(132, 141, 68, "darkmetal", "171925", 2)
    )
    for r in range(54, 67, 4):
        o += c(132, 141, r, "", "9299ab", 1.3)
    o += (
        c(132, 141, 52, "lens", "06080d", 3)
        + c(132, 141, 31, "", "ab9cfd", 2, 0.54)
        + c(132, 141, 21, "screen")
    )
    return (
        o
        + rot(-25, 114, 112, e(114, 112, 23, 11, "glass"))
        + c(154, 161, 7, "fff", "", 1, 0.75)
        + star(202, 74, 0.92)
    )


def calculator():
    o = (
        floor_shadow(231, 97, 13)
        + b(37, 20, 182, 211, 16, "darkmetal", "303649", 2)
        + b(37, 16, 182, 208, 16, "steel", "414555", 2)
    )
    o += b(49, 28, 158, 51, 8, "screen", "ffffff", 2) + b(
        53, 32, 150, 43, 6, "bccfa5", "21231b", 2
    )
    for j, digit in enumerate(["bc", "abdeg", "abcdg"]):
        for k, seg in zip(
            "abcdefg",
            [
                "M2 0H15",
                "M17 2V12",
                "M17 16V26",
                "M15 28H2",
                "M0 26V16",
                "M0 12V2",
                "M2 14H15",
            ],
        ):
            o += xy(
                119 + j * 26, 40, line(seg, "27372c", 3.5, 1 if k in digit else 0.1)
            )
    for row in range(4):
        for j in range(4):
            x, y = 50 + j * 40, 89 + row * 32
            if row == 3 and j == 3:
                continue
            h = 58 if row == 2 and j == 3 else 26
            o += b(x, y + 2, 34, h, 5, "ink") + b(
                x, y, 34, h, 5, "binding" if j == 3 else "ivory", "434857", 1.3
            )
            if j == 3:
                o += xy(
                    x + 17,
                    y + h / 2,
                    line(
                        ["M-7 0H7M0 -7V7", "M-7 0H7", "M-7 -4H7M-7 4H7"][row], "fff", 3
                    ),
                )
            else:
                o += b(x + 12, y + 11, 10, 4, 2, "54596b")
    return o


def monitor(system=False):
    o = (
        floor_shadow(224)
        + p("M103 170H153L163 211H93Z", "metal", "464959", 2)
        + b(69, 209, 118, 14, 7, "rim", "555866", 1.6)
    )
    o += (
        b(12, 34, 232, 154, 13, "steel", "383c4a", 2.2)
        + b(17, 39, 222, 129, 9, "screen", "12131b", 2)
        + c(128, 178, 4, "ink")
    )
    if system:
        for x in range(32, 228, 16):
            o += line(f"M{x} 43V165", "646a80", 1, 0.59)
        for y in range(54, 166, 16):
            o += line(f"M20 {y}H236", "646a80", 1, 0.59)
        d = "M20 110H64L76 90L96 146L115 54L135 127L150 97L164 110H236"
        o += line(d, "124228", 11) + line(d, "73ff89", 6)
    else:
        o += b(20, 42, 216, 123, 6, "violet") + p(
            "M20 127Q64 72 124 118T236 95V159Q236 165 229 165H27Q20 165 20 159Z",
            "screen",
        )
        o += p("M20 139Q73 85 125 133T236 110Q187 159 126 142T20 153Z", "silk")
    return o + p(
        "M20 97V46Q20 41 26 41H230Q236 41 236 47V64Q139 60 20 133Z", "soft", "", 1, 0.47
    )


def shopping():
    o = floor_shadow(225) + p("M46 69H210L230 222H27Z", "spine", "302466", 2)
    o += p("M210 69L191 85H63L46 69Z", "screen") + p(
        "M46 69L63 85L48 211L27 222Z", "steel"
    )
    for x in (95, 164):
        o += c(x, 104, 11, "rim", "1c203b", 2) + c(x, 104, 7, "screen")
    h = "M95 104V60C95 11 164 11 164 60V104"
    o += line(h, "1e2144", 14) + line(h, "rim", 10) + line(h, "fff", 2, 0.67)
    o += p("M65 88H193L198 121Q113 106 59 147Z", "glass", "", 1, 0.47)
    for i in range(4):
        x, y = 111 + (i % 2) * 33, 147 + (i // 2) * 33
        o += b(x - 12, y - 11, 25, 25, 5, "screen") + b(
            x - 12, y - 13, 25, 25, 5, ["ivory", "ruby", "led", "ivory"][i]
        )
    return o + line("M51 219H226", "fff", 2, 0.57)


def lock():
    o = floor_shadow(228, 106) + line("M71 130V78A57 57 0 0 1 185 78V130", "323649", 28)
    o += line("M71 130V78A57 57 0 0 1 185 78V130", "rim", 24) + line(
        "M66 130V78A62 62 0 0 1 190 78V130", "fff", 3, 0.8
    )
    o += b(38, 101, 180, 126, 16, "metal", "353847", 2) + b(
        43, 106, 170, 116, 12, "", "fff", 2, 0.7
    )
    cut = "M116 166A21 21 0 1 1 140 166L147 199H109Z"
    return o + xy(0, 3, p(cut, "fff")) + p(cut, "screen", "151729", 2)


def loupe():
    grip = rot(
        -45,
        146,
        146,
        b(130, 144, 32, 112, 12, "metal", "23263a", 2)
        + b(127, 174, 38, 90, 13, "darkmetal", "111627", 2)
        + b(125, 171, 42, 11, 4, "steel", "363949", 2),
    )
    return (
        floor_shadow(231)
        + grip
        + bezel(101, 100, 84)
        + c(101, 100, 73, "violet")
        + p("M34 94A68 68 0 0 1 167 85Q94 82 34 124Z", "glass")
        + line("M59 151Q113 190 157 133", "fff", 4, 0.75)
        + star(47, 59, 0.72)
    )


def book(color, shape):
    binding = grad(
        "binding" + color,
        " ".join(pig(color, t) for t in (-0.64, -0.29, 0.31, 0, -0.52)),
        "h",
    )
    art = b(41, 28, 173, 196, 13, binding, "222638", 2) + b(
        50, 33, 161, 184, 9, "sheet", "41475b", 2
    )
    for y in (204, 208, 212):
        art += line(f"M58 {y}H207", "777a8c", 1, 0.64)
    art += b(40, 19, 174, 182, 12, enamel(color), "222637", 2) + b(
        43, 22, 167, 175, 10, "", "fff", 2, 0.56
    )
    art += b(40, 20, 33, 180, 10, binding) + line("M75 23V198", "15161e", 2, 0.63)
    for y in (39, 49, 169, 179):
        art += b(41, y, 31, 5, 1, "chrome")
    art += mark(shape, 142, 114, 99, "screen") + mark(shape, 142, 111, 99, "ivory")
    return floor_shadow(229) + rot(-7, 127, 128, art)


def clipboard(shape):
    o = (
        floor_shadow(231)
        + b(42, 36, 172, 193, 15, "steel", "353745", 2)
        + b(50, 44, 156, 174, 7, "paper", "62667c", 2)
    )
    for y in (76, 95, 114, 133, 152, 171, 190):
        o += line(f"M56 {y}H201", "b3bed0", 1.6)
    o += (
        c(128, 35, 21, "rim", "383c46", 2)
        + c(128, 32, 9, "screen")
        + b(82, 35, 92, 27, 7, "metal", "383d48", 2)
    )
    return o + inset(shape, 128, 144, 125, "binding")


def firefox():
    # Separate enamel ribbons surround a violet glass core.
    grad("flame", "ffdae0 ff7090:1:22 ff244c:1:51 ba1350:1:78 621143", "d")
    o = floor_shadow(232, 109) + glass_button(131, 129, 91, "673cc6")
    o += p(
        "M163 17C204 39 242 79 235 143C230 207 162 252 95 228C37 208 3 147 28 90Q27 65 48 38Q53 59 72 59Q93 44 115 48L101 68Q115 86 139 88C135 101 124 106 110 107Q95 115 91 130Q117 152 143 134L161 141Q128 187 78 162C106 210 199 185 199 122Q200 93 174 68Q151 48 163 17Z",
        "flame",
        "731140",
        2,
    )
    o += p(
        "M163 18Q186 57 190 22Q199 53 224 83Q245 140 205 174Q216 131 188 95Q159 55 163 18Z",
        "ruby",
    )
    o += p(
        "M25 112Q43 173 95 185Q166 213 222 153Q180 231 101 213Q37 202 25 112", "binding"
    )
    o += line(
        "M46 54Q38 72 40 95M53 185Q106 249 184 207M175 47Q203 80 211 109",
        "ffbec8",
        3,
        0.8,
    )
    return o + p("M55 80Q68 72 86 82Q76 97 55 80Z", "screen") + c(73, 83, 3, "fff")


def sheet(shape, color):
    o = floor_shadow(232, 106, 12)
    page = "M46 18Q46 13 52 13H159L211 65V222Q211 230 203 230H52Q46 230 46 224Z"
    o += xy(1, 4, p(page, "898d9c", "42495a", 2)) + p(page, "paper", "696e82", 1.8)
    o += line("M50 219V17H155", "fff", 3) + b(58, 26, 6, 33, 2, color)
    for y, w in ((31, 70), (42, 55), (53, 63)):
        o += line(f"M75 {y}h{w}", "9aa1b0", 3)
    o += p("M157 15L211 66L159 73Z", "30364b", "", 1, 0.32) + p(
        "M159 13V59Q159 66 166 66H211Z", "steel", "656d82", 1.4
    )
    o += inset(shape, 128, 133, 117, pig(color, -0.23))
    o += b(40, 195, 176, 30, 5, enamel(color), "32374d", 1.4) + b(
        43, 198, 170, 11, 3, "glass"
    )
    return o + line("M86 216H170", "fff", 1.5, 0.76)


def device(name):
    o = floor_shadow(223, 108, 15)
    if name == "computer":
        return monitor()
    if name == "computer-laptop":
        return (
            o
            + b(29, 44, 198, 145, 11, "ink", "70798a", 2)
            + b(36, 52, 184, 126, 4, "violet")
            + p("M36 103Q91 49 160 105T220 96V178H36Z", "screen")
            + p(
                "M30 186H226L248 210Q248 222 233 222H23Q8 222 8 210Z",
                "rim",
                "555d6b",
                2,
            )
            + line("M11 209H245", "fff", 3)
            + b(103, 208, 50, 7, 3, "ink")
        )
    if name in ("phone", "input-tablet"):
        x = 64 if name == "phone" else 39
        return (
            floor_shadow(236, 102)
            + b(x, 17, 256 - x * 2, 216, 18, "chrome", "393e51", 2)
            + b(x + 4, 21, 248 - x * 2, 208, 15, "screen")
            + b(x + 10, 39, 236 - x * 2, 161, 7, "violet")
            + b(110, 27, 36, 4, 2, "darkmetal")
            + c(128, 214, 10, "rim")
            + c(128, 214, 8, "ink")
            + p(
                f"M{x + 10} 161V48Q{x + 10} 39 {x + 19} 39H{237 - x}Q{246 - x} 39 {246 - x} 49V88Z",
                "glass",
            )
        )
    if name == "input-keyboard":
        o = floor_shadow(194, 122) + b(9, 66, 238, 129, 10, "steel", "414656", 2)
        for j in range(5):
            for i in range(10):
                if j == 4 and 2 < i < 8:
                    continue
                x, y = 18 + i * 22, 75 + j * 22
                o += b(x, y, 129 if j == 4 and i == 2 else 19, 19, 4, "screen") + line(
                    f"M{x + 4} {y + 3}h10", "fff", 2, 0.5
                )
        return o
    if name == "input-mouse":
        return (
            floor_shadow(230, 90)
            + b(61, 21, 134, 208, 65, "steel", "454956", 2)
            + b(66, 24, 124, 195, 61, "silk")
            + line("M128 23V125M63 114Q128 135 193 114", "353845", 3)
            + b(116, 54, 24, 51, 11, "screen")
            + b(121, 56, 14, 45, 6, "rim")
        )
    if name in (
        "drive-harddisk",
        "drive-harddisk-solidstate",
        "drive-removable-media-usb",
        "network-server",
        "network-router",
        "audio-card",
    ):
        if name == "drive-removable-media-usb":
            stick = (
                b(92, 19, 72, 78, 4, "metal", "313748", 2)
                + b(105, 30, 13, 16, 1, "ink")
                + b(138, 30, 13, 16, 1, "ink")
                + b(80, 80, 96, 145, 18, "darkmetal", "191925", 2)
                + b(85, 84, 86, 135, 15, "", "fff", 2, 0.57)
            )
            return floor_shadow(228) + rot(
                28,
                128,
                124,
                stick
                + mark(ip.glyph("devices", name), 128, 145, 84, "ivory")
                + b(121, 196, 14, 7, 3, "led"),
            )
        tiers = 3 if name == "network-server" else 1
        if name == "network-router":
            o += line("M52 170L38 32M204 170L218 32", "ink", 10)
        for i in range(tiers):
            y = 156 - (tiers - i - 1) * 61
            o += xy(
                0,
                y,
                p("M26 4L47 -34H209L230 4Z", "steel", "485065", 2)
                + b(24, 0, 208, 62, 10, "metal", "494e5d", 2)
                + b(31, 7, 194, 46, 6, "ink")
                + b(44, 25, 119, 9, 4, "screen")
                + c(207, 30, 6, "led"),
            )
        if tiers == 1 and name != "network-router":
            o += p(
                "M25 156L53 41Q54 35 64 35H192Q202 35 203 41L231 156Z",
                "steel",
                "54576a",
                2,
            )
            if name == "drive-harddisk":
                o += (
                    e(128, 97, 58, 47, "chrome", "383940", 2)
                    + e(128, 97, 20, 15, "darkmetal")
                    + e(128, 97, 8, 6, "rim")
                    + p("M184 58L148 102L191 74Z", "ink")
                )
            else:
                o += inset(ip.glyph("devices", name), 128, 96, 105)
        return o
    if name == "media-optical":
        o = floor_shadow(229) + c(128, 125, 103, "chrome", "6a7080", 2)
        for j in range(4):
            o += rot(
                j * 90,
                128,
                125,
                p("M128 125L81 36Q126 14 180 39Z", "violet", "", 1, 0.46)
                + p("M128 125L103 28L124 25Z", "fff", "", 1, 0.6),
            )
        for r in range(45, 101, 3):
            o += c(128, 125, r, "", "fff", 0.65, 0.62)
        return o + c(128, 125, 39, "steel", "fff", 2) + c(128, 125, 22, "ink", "fff", 2)
    if name == "cpu":
        o = floor_shadow(224)
        for j in range(4):
            for i in range(10):
                o += rot(
                    90 * j,
                    128,
                    123,
                    b(58 + 15 * i, 14, 7, 25, 2, "metal", "464759", 1.6),
                )
        return (
            o
            + b(38, 33, 180, 180, 11, "darkmetal", "191b23", 2)
            + b(62, 57, 132, 132, 4, "steel")
            + inset(ip.glyph("devices", "cpu"), 128, 123, 109)
        )
    if name == "audio-speakers":
        o = floor_shadow(227, 122)
        for x in (18, 133):
            o += b(x, 30, 105, 195, 11, "darkmetal", "171725", 2) + b(
                x + 4, 34, 97, 187, 9, "", "fff", 1, 0.57
            )
            for y, r in [(75, 29), (162, 45)]:
                o += (
                    bezel(x + 52, y, r)
                    + c(x + 52, y, r - 10, "record")
                    + c(x + 52, y, r * 0.4, "steel")
                )
        return o
    if name == "battery":
        o += (
            b(94, 20, 68, 20, 7, "metal", "181922", 2)
            + b(68, 34, 120, 186, 14, "steel", "444752", 2)
            + b(75, 42, 106, 170, 10, "screen")
        )
        for y in (87, 128, 169):
            o += b(81, y, 94, 36, 6, enamel("32ac40")) + b(
                84, y + 2, 88, 16, 5, "glass"
            )
        return o
    if name in ("camera-web", "camera-video", "projector"):
        o = floor_shadow(216)
        if name == "camera-video":
            return (
                o
                + p("M160 106L234 64V194L160 152Z", "ink", "131521", 2)
                + b(17, 57, 153, 146, 23, "steel", "333543", 2)
                + b(24, 65, 139, 124, 14, "darkmetal")
                + c(52, 95, 14, "ruby")
                + b(48, 146, 95, 13, 5, "rim")
            )
        if name == "camera-web":
            o += b(51, 188, 154, 29, 11, "rim", "303644", 2) + c(
                128, 117, 96, "steel", "393b48", 2
            )
        else:
            o += b(13, 68, 230, 137, 19, "steel", "313441", 2)
            for i in range(7):
                o += b(29, 94 + i * 12, 57, 6, 3, "ink")
        x, y = (128, 116) if name == "camera-web" else (166, 135)
        return (
            o
            + bezel(x, y, 63)
            + c(x, y, 51, "lens")
            + c(x, y, 23, "screen")
            + e(x - 7, y - 26, 29, 12, "glass")
        )
    if name == "audio-input-microphone":
        o += (
            b(112, 152, 32, 65, 8, "metal")
            + b(64, 208, 128, 16, 7, "rim", "393c48", 2)
            + line("M64 93V112A64 64 0 0 0 192 112V93", "ink", 15)
            + line("M64 93V112A64 64 0 0 0 192 112V93", "chrome", 9)
            + b(82, 21, 92, 142, 45, "metal", "30313a", 2)
        )
        for j in range(7):
            o += b(94, 48 + 12 * j, 68, 6, 3, "ink")
        return o + c(128, 142, 6, "ruby")
    if name in ("media-floppy", "media-flash-sd-mmc"):
        sd = name.endswith("mmc")
        x = 51 if sd else 30
        o += p(f"M{x} 32H{222 - x}L{256 - x} 69V222H{x}Z", "darkmetal", "121218", 2)
        if sd:
            for j in range(6):
                o += b(63 + j * 20, 39, 14, 43, 2, "steel")
        else:
            o += b(82, 32, 97, 62, 4, "metal") + b(146, 36, 19, 53, 1, "screen")
        return (
            o
            + b(x + 18, 112, 220 - x * 2, 110, 7, "paper")
            + b(x + 18, 112, 220 - x * 2, 26, 4, "binding")
            + line(f"M{x + 29} 165H{227 - x}M{x + 29} 184H{227 - x}", "a7afc1", 3)
        )
    return None


# Approved artwork shared literally by both modes.
APPROVED = {
    "start-here-kde-plasma": "launcher",
    "system-file-manager": "files",
    "internet-web-browser": "web",
    "internet-mail": "mail",
    "multimedia-player": "music",
    "preferences-desktop-wallpaper": "photos",
    "internet-chat": "chat",
    "office-calendar": "calendar",
    "knotes": "notes",
    "utilities-terminal": "terminal",
    "multimedia-video-player": "videos",
    "systemsettings": "settings",
}
OBJECTS = {
    "accessories-calculator": calculator,
    "clock": clock,
    "camera-photo": camera,
    "spectacle": camera,
    "system-software-install": shopping,
    "system-lock-screen": lock,
    "utilities-search": loupe,
    "preferences-desktop-display": monitor,
    "utilities-system-monitor": lambda: monitor(True),
    "firefox": firefox,
    "user-home": home,
    "user-trash": lambda: trash(False),
    "user-trash-full": lambda: trash(True),
    "user-recent": clock,
}
PALETTE = {
    "preferences-system-power": "4caa49",
    "applications-multimedia": "b23072",
    "youtube": "d6132f",
    "youtube-music": "c00d28",
    "org.kde.kleopatra": "4564bd",
    "instagram": "ae317d",
    "anaconda": "278a49",
    "dropbox": "3749d4",
    "teams": "6955c6",
    "google-drive": "239d49",
    "soundcloud": "e0375b",
    "reddit": "cd2949",
    "kdeconnect-sms": "257e45",
    "utilities-terminal-emulator": "414657",
    "kcolorchooser": "9841b4",
}


def temper(src):
    # Translate older B2F metals to nickel and the enamel to the approved cool hues.
    def color(m):
        s = m[1]
        if len(s) == 3:
            s = "".join(x * 2 for x in s)
        h, t, sat = colorsys.rgb_to_hls(*(v / 255 for v in bytes.fromhex(s)))
        if sat < 0.24 or t < 0.12:
            h = 0.62
            sat = min(0.15, sat)
        elif 0.022 < h < 0.18:
            if t > 0.76 or t < 0.34 or sat < 0.56:
                h = 0.62
                sat = 0.12
            else:
                h = 0.966
        elif 0.415 < h < 0.615:
            h = 0.64
            sat *= 0.81
        return "#" + "".join(
            f"{round(255 * v):02x}" for v in colorsys.hls_to_rgb(h, t, sat)
        )

    return re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?=")', color, src)


def heritage(name):
    # Retain freeform product and brand paths. Remove the old stacked cast shadows.
    path = ip.ROOT / "b2f/scalable/apps" / (name + ".svg")
    if name == "Alacritty" and not path.exists():
        path = path.with_name("alacritty.svg")
    if not path.is_file():
        return None
    src = path.read_text()
    if 'id="alu"' not in src or 'viewBox="0 0 128 128"' not in src:
        return None
    head, body = src.split("</defs>", 1)
    body = body.split("</svg>")[0]
    body = re.sub(r'^(?:<ellipse [^>]+opacity="0\.\d+"\s*/>){3}', "", body)
    old = re.findall(
        r'<((?:linear|radial)Gradient) id="([^"]+)"([^>]*>.*?</\1>)', head, re.DOTALL
    )
    used = set(re.findall(r"url\(#(.*?)\)", body))
    pigments = "".join(
        f'<{tag} id="{key}"{rest}' for tag, key, rest in old if key in used
    )
    # Give transparent silhouettes the same optical footprint and depth as the originals.
    o = document(floor_shadow(228, 111, 13))
    paths = g("translate(128 122) scale(2.1) translate(-64 -62)", body)
    return o.replace("</defs>", temper(pigments) + "</defs>").replace(
        "</svg>", temper(paths) + "</svg>"
    )


# The compact controls and enamel medallions share 24-unit vector geometry.
CONTROLS = json.loads((Path(__file__).parent / "controls.json").read_text())


def preference(name):
    return CONTROLS[name]


@cache
def illustration(cat, name):
    if cat == "places" and name.startswith("folder"):
        return folder(name)
    if cat == "apps" and name in APPROVED:
        return master(APPROVED[name])
    if name == "audio-headphones":
        return headphones()
    if name in OBJECTS:
        return document(OBJECTS[name]())
    if cat == "devices":
        obj = device(name)
        if obj:
            return document(obj)
    if not (ip.REF / "scalable" / cat / (name + ".svg")).exists():
        swatch = "575f7f"
        for word, shade in [
            ("keyboard", "4d558a"),
            ("touch", "7150a4"),
            ("network", "475db0"),
            ("system", "454e67"),
            ("theme", "7349b3"),
            ("desktop", "505c86"),
            ("splash", "993570"),
            ("feedback", "188139"),
            ("password", "b62658"),
            ("search", "7650b3"),
            ("location", "bb255a"),
            ("vpn", "26703e"),
            ("pdf", "ac1840"),
        ]:
            if word in name:
                swatch = shade
                break
        return document(emblem(preference(name), swatch))
    shape = ip.glyph(cat, name)
    mid = PALETTE.get(name, accent(name, cat))
    if cat == "mimetypes":
        return document(sheet(shape, mid))
    if name in (
        "accessories-dictionary",
        "user-bookmarks",
        "applications-education",
        "okular",
        "applications-office",
    ):
        return document(book(mid, shape))
    if name in ("klipper", "org.gnome.Todo", "org.kde.marknote-tasks", "ticktick"):
        return document(clipboard(shape))
    if cat == "apps":
        brand = None if name == "google-chrome" else heritage(name)
        if brand:
            return brand
    return document(emblem(shape, mid))


def printer():
    o = floor_shadow(227) + b(52, 19, 152, 127, 4, "paper", "3d4051", 2)
    for y in range(36, 83, 11):
        o += line(f"M72 {y}h{90 if y == 80 else 110}", "a7acbf", 3)
    o += p("M19 119L38 83H218L237 119Z", "darkmetal", "161925", 2) + b(
        17, 106, 222, 88, 13, "metal", "494b5c", 2
    )
    o += (
        b(27, 125, 202, 59, 7, "ink")
        + b(37, 148, 182, 25, 6, "screen")
        + c(218, 116, 6, "led")
    )
    o += p("M60 159H196L213 224H43Z", "sheet", "53556a", 1.7)
    for i, colr in enumerate(["474dac", "7c3aaf", "ba2255", "207947"]):
        o += b(72 + 28 * i, 181, 26, 16, 2, colr)
    return o + line("M75 209H181", "83899b", 3)


def headphones():
    src = master("music")
    start = src.index("</defs>") + len("</defs>")
    # The studio version exposes the padded arch, without the music record.
    arch = src.index('<path d="M32 153')
    return src[:start] + floor_shadow(222, 122) + src[arch:]


def gamepad():
    d = "M98 67Q128 82 158 67C210 43 221 96 235 168C244 221 215 233 188 197L164 166H92L68 197C41 233 12 221 21 168C35 96 46 43 98 67Z"
    o = (
        floor_shadow(218)
        + xy(0, 7, p(d, "darkmetal", "171b25", 2))
        + p(d, "steel", "262938", 2)
    )
    o += p("M44 116Q47 58 88 68Q124 85 155 72Q204 51 212 114Q141 92 44 116Z", "glass")
    o += c(76, 111, 34, "rim", "fff", 1.5) + p(
        "M67 85H85V102H102V120H85V137H67V120H50V102H67Z", "screen", "111523", 2
    )
    for x, y, k in [
        (182, 90, "613abd"),
        (182, 133, "299c57"),
        (161, 111, "445bc3"),
        (203, 111, "cd1748"),
    ]:
        o += glass_button(x, y, 10, k)
    for x in (112, 144):
        o += b(x - 11, 135, 22, 8, 4, "ink", "fff", 1)
    return o


def parcel():
    o = floor_shadow(232)
    for coords, fill in [
        ("M27 65L128 18L229 65L128 116Z", "sheet"),
        ("M27 65L128 116V233L27 181Z", "steel"),
        ("M128 116L229 65V181L128 233Z", "ink"),
    ]:
        o += p(coords, fill, "30374d", 2)
    o += p("M65 47L89 36L190 84V140L178 136L165 151V96Z", "spine", "34265c", 1.2)
    o += p("M44 121L105 152V193L44 161Z", "paper", "808498", 1)
    for x in (55, 60, 68, 72, 82, 87, 93, 97):
        o += line(f"M{x} {137 + (x - 55) * 0.51}v21", "262734", 2 if x % 2 else 4)
    return o + line("M30 67L128 117L226 67M128 117V229", "fff", 2, 0.68)


def editor():
    o = floor_shadow(227)
    a = b(40, 24, 160, 193, 7, "steel", "5a5b70", 2) + b(
        40, 18, 160, 194, 6, "paper", "767a92", 1.8
    )
    for y in range(62, 198, 16):
        a += line(f"M47 {y}H191", "99a3bf", 1.4, 0.6)
    a += line("M68 23V210", "ed94ae", 1.6) + b(41, 18, 158, 28, 4, "binding")
    for i in range(7):
        a += c(55 + i * 21, 32, 4, "rim") + c(55 + i * 21, 32, 2, "screen")
    for y, w in [(73, 71), (89, 91), (105, 68), (121, 53), (153, 41)]:
        a += line(f"M78 {y}h{w}", "535c70", 3)
    o += rot(-9, 119, 119, a)
    pencil = (
        b(143, 15, 34, 173, 6, "spine", "242339", 1.8)
        + b(143, 14, 34, 22, 5, "binding")
        + b(141, 29, 38, 20, 2, "metal", "242638", 1.6)
    )
    pencil += (
        p("M143 184Q150 176 157 184L164 179L177 184L160 223Z", "steel", "444458", 1.6)
        + p("M154 210H166L160 225Z", "ink")
        + line("M151 54V172", "fff", 2, 0.62)
    )
    return o + rot(34, 160, 128, xy(4, 4, blur(3, pencil, 0.45)) + pencil)


def weather():
    o = floor_shadow(215)
    for t in range(0, 360, 30):
        o += rot(t, 94, 99, line("M94 22v14", "be3669", 7))
    o += glass_button(94, 99, 50, "df3662")
    d = "M68 210A42 42 0 0 1 67 126C80 61 174 61 187 126A42 42 0 0 1 188 210Z"
    return (
        o
        + p(d, "ivory", "71778a", 2)
        + p("M34 160Q39 133 70 131C85 66 172 71 181 130Q103 121 34 160Z", "glass")
        + line("M47 195Q55 203 76 203H184Q200 203 210 195", "fff", 3, 0.78)
    )


def palette_tray():
    o = floor_shadow(223)
    d = "M131 20C38 20 -7 122 41 183C77 232 142 226 145 199C147 176 113 172 122 149C134 121 182 172 215 141C261 92 205 20 131 20Z"
    o += xy(0, 6, p(d, "darkmetal", "202333", 2)) + p(d, "steel", "505262", 2)
    for x, y, k in [
        (68, 154, "dc1b58"),
        (67, 97, "a234bc"),
        (113, 61, "3c48bf"),
        (169, 70, "30843e"),
    ]:
        o += glass_button(x, y, 19, k)
    o += rot(
        40,
        171,
        125,
        b(163, 15, 16, 130, 8, "spine", "151a34", 2)
        + b(158, 126, 26, 44, 3, "metal", "272934", 1.5)
        + p(
            "M158 167H184Q199 198 161 219Q167 207 156 197Q144 184 158 167Z",
            "ruby",
            "571126",
            2,
        ),
    )
    return o


OBJECTS.update(
    {
        "printer": printer,
        "cups": printer,
        "input-joystick": gamepad,
        "applications-games": gamepad,
        "ark": parcel,
        "accessories-text-editor": editor,
        "org.kde.kweather": weather,
        "kcolorchooser": palette_tray,
        "applications-graphics": palette_tray,
        "accessories-paint": palette_tray,
    }
)
