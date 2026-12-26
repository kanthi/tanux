"""Rebuild CX Splash from the Tanux icon index and editable vector designs."""

import json
import os
import re
from pathlib import Path
from xml.etree import ElementTree as ET

import art
import library
import studio
import symbols
from art import g, l, lift, r
from variants import VARIANTS, monochrome, neutral

HERE = Path(__file__).resolve().parent
assets = HERE.parents[1] / "assets"
ET.register_namespace("", "http://www.w3.org/2000/svg")


def write(dst, s):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink():
        dst.unlink()
    dst.write_text(s)


def glyph(src, folder=False):
    root = ET.parse(src).getroot().find("{*}g")
    if folder and len(root) > 1 and root[-1].tag.endswith("}g"):
        root = root[-1]
    return "".join(ET.tostring(e, encoding="unicode") for e in root).replace(
        ' xmlns="http://www.w3.org/2000/svg"', ""
    )


def embossed(body, x, y, scale, paint="snow"):
    def layer(color, dy, opacity):
        return g(
            body.replace("currentColor", art.color(color)).replace(
                'opacity="0.33"', 'opacity=".35"'
            ),
            f"translate({x} {y + dy}) scale({scale})",
            opacity,
        )

    return (
        layer("#110d25", 2.2, 0.24) + layer("#110d25", 1.2, 0.35) + layer(paint, 0, 1)
    )


def folder_mark(key, src):
    mark = glyph(src, True)
    if key == "projects":
        mark = r(2, 3, 20, 18, 3, "none", "currentColor", 2) + l(
            "M7 8V16M12 8V12M17 8V14", "currentColor", 2.5
        )
    if key == "system":
        mark = (
            l("M2 7H22M2 17H22", "currentColor", 2.5)
            + art.o(7, 7, 3.4, "currentColor")
            + art.o(17, 17, 3.4, "currentColor")
        )
    if key == "archive":
        mark = (
            r(2, 3, 20, 5, 1, "currentColor")
            + r(4, 9, 16, 11, 1, "none", "currentColor", 2)
            + l("M10 13H14", "currentColor", 2)
        )
    return mark


def place(name, src, dark):
    key = name.removeprefix("folder-")
    if key.startswith("user-trash"):
        return "steel" if dark else "tin", lift("M24 30H76L69 83H31Z", "metal") + r(
            19, 21, 62, 8, 4, "metal"
        ) + r(41, 15, 18, 5, 2, "iron") + l(
            "M38 41L41 73M50 41V73M62 41L59 73", "iron", 4
        ) + (r(30, 33, 40, 5, 1, "leaf") if key.endswith("full") else "")
    c = {
        "applications": "indigo",
        "archive": "leather",
        "cloud": "aqua",
        "development": "ink",
        "encrypted": "copper",
        "html": "peach",
        "link": "mint",
        "mail": "ocean",
        "new": "jade",
        "recent": "gray",
        "remote": "indigo",
        "saved-search": "pink",
        "sync": "mint",
        "system": "steel",
        "upload": "jade",
        "network-wired-place": "gray",
        "network-workgroup": "ocean",
        "user-bookmarks": "ruby",
        "user-recent": "purple",
        "music": "pink",
        "templates": "gold",
        "desktop": "lake",
        "documents": "blue",
        "downloads": "leaf",
        "pictures": "peach",
        "videos": "purple",
        "publicshare": "mint",
        "projects": "purple",
        "locked": "gray",
        "favorites": "red",
        "games": "green",
        "user-home": "peach",
    }.get(key, "blue")
    if not name.startswith("folder"):
        return c, embossed(glyph(src), 14, 14, 3)
    folder = lift(
        "M9 74V29Q9 19 19 19H37Q41 19 46 25H81Q91 25 91 35V74Z", "iron" if dark else c
    )
    folder += (
        r(15, 29, 70, 43, 6, "paper", "#d8c6bb")
        + r(13, 33, 74, 42, 6, "snow", "#cdcfdb")
        + lift("M8 48Q8 38 18 38H82Q92 38 92 48V70Q92 83 79 83H21Q8 83 8 70Z", c)
        + g(l("M12 46Q13 41 19 41H81Q87 41 88 46", "#fff", 1.2), "", 0.45)
    )
    if key != "folder":
        mark = folder_mark(key, src)
        folder += embossed(mark, 32, 42, 1.5)
    return ("night" if dark else "snow"), folder


def build_icons(variant):
    dark = variant.dark
    suffix = "-dark" if dark else ""
    base = assets / "icons" / ("cx-simple" + suffix)
    dest = base.with_name(variant.icon)
    idx = (base / "index.theme").read_text().replace("cx-simple", "cx-splash")
    idx = re.sub("Name=.*", "Name=" + variant.title, idx)
    if dark:
        idx = re.sub("Inherits=.*", "Inherits=breeze-dark,breeze,hicolor", idx)
    write(
        dest / "index.theme",
        re.sub(
            "Comment=.*",
            "Comment=Glossy tactile icons and rounded two-tone symbols for Plasma",
            idx,
        ),
    )
    custom = art.signature(dark, variant.mono) | art.extras() | studio.collection()
    devices = library.hardware()
    for n, (c, body) in custom.items():
        write(
            dest / "scalable/apps" / (n + ".svg"),
            art.art(n, c, body, dark, variant.mono),
        )
    for src in sorted(base.rglob("*.svg")):
        rel = src.relative_to(base)
        size, cat, f = rel.parts
        out = dest / rel
        out.parent.mkdir(exist_ok=True, parents=True)
        if src.is_symlink():
            if out.is_symlink():
                out.unlink()
            out.symlink_to(os.readlink(src))
            continue
        if (
            size == "scalable"
            and cat in ("apps", "places", "mimetypes", "devices", "categories")
            and not src.stem.endswith("-symbolic")
        ):
            name = src.stem
            if cat == "apps":
                if name not in custom:
                    raise ValueError(f"Missing application artwork for {name}")
                continue
            key = base / "22x22" / cat / (name + "-symbolic.svg")
            if not key.exists():
                key = key.with_name(f)
            if cat == "places":
                mat, body = place(name, key, dark)
            elif cat == "devices":
                mat, body = devices[name]
            elif cat == "mimetypes":
                mat, body = None, library.file_art(name, glyph(key), dark)
            else:
                mat = {
                    "applications-all": "purple",
                    "applications-education": "leather",
                    "applications-graphics": "pink",
                    "applications-internet": "blue",
                    "applications-office": "ocean",
                    "applications-science": "mint",
                    "applications-system": "gray",
                    "preferences-desktop": "indigo",
                    "preferences-desktop-font": "ink",
                    "preferences-desktop-theme": "peach",
                    "preferences-system-hardware": "steel",
                    "preferences-system-security": "jade",
                }[name]
                body = embossed(glyph(key), 14, 14, 3)
                if name == "preferences-desktop-theme":
                    body = (
                        art.bead(39, 40, 19, "ruby")
                        + art.bead(61, 40, 19, "gold")
                        + art.bead(50, 61, 19, "aqua")
                    )
            result = art.art(name, mat, body, dark, variant.mono)
        else:
            result = symbols.render(src, cat, size, variant)
        write(out, result)
    for alias, target in {
        "plasmadiscover": "system-software-install",
        "org.kde.plasmadiscover": "system-software-install",
        "org.kde.merkuro.calendar": "office-calendar",
        "org.kde.calendar": "office-calendar",
        "org.kde.angelfish": "internet-web-browser",
        "org.kde.tokodon": "internet-chat",
        "org.kde.neochat": "internet-chat",
        "org.kde.kalendar": "office-calendar",
        "org.kde.marknote": "knotes",
        "org.kde.gwenview": "koko",
        "org.kde.kwrite": "accessories-text-editor",
        "org.kde.kmail2": "internet-mail",
        "org.kde.amarok": "amarok",
        "org.gnome.Evolution": "internet-mail",
        "org.gnome.Snapshot": "camera-photo",
        "org.kde.plasma.kickoff": "cx-splash",
        "org.kde.kontact": "internet-mail",
        "org.kde.kaddressbook": "preferences-system-users",
        "org.kde.falkon": "internet-web-browser",
        "org.kde.kongress": "office-calendar",
        "org.kde.korganizer": "office-calendar",
    }.items():
        file = dest / "scalable/apps" / (alias + ".svg")
        if not file.exists():
            file.symlink_to(target + ".svg")
    for size in (16, 22):
        tile = (dest / "scalable/apps/cx-splash.svg").read_text()
        write(
            dest / f"{size}x{size}/apps/cx-splash.svg",
            tile.replace('="48"', f'="{size}"', 2),
        )
    print(dest, len(list(dest.rglob("*.svg"))))


def frame(prefix, color, radius, opacity, y, indicator=False):
    # FrameSvg stretches the four edges and center independently.
    r = radius
    start = 2
    end = start + r + 24
    a = start + r
    parts = {
        "center": f"M{a} {a}h24v24h-24Z",
        "top": f"M{a} 2h24v{r}h-24Z",
        "bottom": f"M{a} {end}h24v{r}h-24Z",
        "left": f"M2 {a}h{r}v24H2Z",
        "right": f"M{end} {a}h{r}v24h-{r}Z",
        "topleft": f"M2 {a}a{r} {r} 0 0 1 {r} -{r}v{r}Z",
        "topright": f"M{end} 2a{r} {r} 0 0 1 {r} {r}h-{r}Z",
        "bottomleft": f"M2 {end}a{r} {r} 0 0 0 {r} {r}v-{r}Z",
        "bottomright": f"M{end} {end + r}a{r} {r} 0 0 0 {r} -{r}h-{r}Z",
    }
    svg = f'<g transform="translate(0 {y})" fill="{color}">\n'
    for name, d in parts.items():
        svg += f'<g id="{prefix}{name}"><path d="{d}" opacity="{opacity}"/>'
        if indicator and name == "left":
            svg += f'<rect x="3" y="{a + 6}" width="3" height="12" rx="1"/>'
        svg += "</g>\n"
    return svg + "</g>\n"


def surface(parts, margin):
    h = 64 * len(parts)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="{h}" viewBox="0 0 64 {h}">\n'
    for i, (prefix, col, radius, alpha, dash) in enumerate(parts):
        svg += frame(prefix, col, radius, alpha, i * 64, dash)
        for side in ["top", "bottom", "left", "right"]:
            w, t = (2, margin) if side in ["top", "bottom"] else (margin, 2)
            svg += f'<rect id="{prefix}hint-{side}-margin" x="57" y="{i * 64 + 1}" width="{w}" height="{t}" opacity="0"/>\n'
    return svg + "</svg>\n"


def rgb(hexcode):
    return ",".join(str(n) for n in bytes.fromhex(hexcode))


def layout(variant):
    return (
        (HERE / "dock.js")
        .read_text()
        .replace("CX Splash", "CX " + variant.collection)
        .replace("cx-splash", variant.launcher)
    )


def desktop(variant, *, palette=None, description=None, startup=None):
    dark = variant.dark
    mono = variant.mono
    theme, scheme, icon = variant.theme, variant.scheme, variant.icon
    style = assets / "plasma/desktoptheme" / theme
    package = "org.tanux." + theme
    laf = assets / "plasma/look-and-feel" / package
    plugin = {
        "Name": variant.title,
        "License": "MIT",
        "Version": "1.1.0",
        "Description": description
        or (
            "Satin graphite and silver icons with a vertical floating dock"
            if mono
            else "Glossy rounded icons, a lavender Apps grid and a vertical floating dock"
        ),
    }
    for directory, identifier, info in [
        (style, theme, {"X-Plasma-API": "5.0"}),
        (laf, package, {"KPackageStructure": "Plasma/LookAndFeel"}),
    ]:
        info["KPlugin"] = dict(plugin, Id=identifier)
        write(directory / "metadata.json", json.dumps(info, indent=2) + "\n")
    base, view, button, header, fg, muted, accent, link, hover = (
        "231f2c 1a1722 383243 312839 f8f1ff bbb3cc 784093 dcb4ff 65416f"
        if dark
        else "f6f0fa fffbff efe6f5 ecdaf2 382a41 685b76 874298 793384 e7c6f1"
    ).split()
    if mono:
        base, view, button, header, fg, muted, accent, link, hover = (
            "212121 171717 343434 292929 f5f5f5 bbbbbb 555555 dedede 484848"
            if dark
            else "f4f4f4 ffffff eeeeee e5e5e5 202020 565656 414141 333333 cccccc"
        ).split()
    if palette:
        base, view, button, header, fg, muted, accent, link, hover = palette.split()
    colors = f"[General]\nName={variant.title}\nColorScheme={scheme}\nShadeSortColumn=true\n\n[KDE]\ncontrast=5\n"
    for role, bg in {
        "Window": base,
        "View": view,
        "Button": button,
        "Header": header,
        "Selection": accent,
        "Tooltip": header,
        "Complementary": "251e32",
    }.items():
        inverse = role in ("Selection", "Complementary")
        light = dark or inverse
        entries = {
            "BackgroundNormal": bg,
            "BackgroundAlternate": bg if inverse else button if bg != button else base,
            "ForegroundNormal": "ffffff" if inverse else fg,
            "ForegroundInactive": "e2dcf4" if inverse else muted,
            "ForegroundActive": "ffffff" if inverse else link,
            "ForegroundLink": "ffffff" if inverse else link,
            "ForegroundVisited": "e9dbff"
            if inverse
            else "bd94ed"
            if dark
            else "453b99",
            "ForegroundNegative": "ff9d9d" if light else "aa2533",
            "ForegroundPositive": "72e3b6" if light else "086749",
            "ForegroundNeutral": "ffcb80" if light else "875000",
            "DecorationFocus": link,
            "DecorationHover": link,
        }
        colors += f"\n[Colors:{role}]\n" + "".join(
            f"{k}={rgb(neutral(v) if mono else v)}\n" for k, v in entries.items()
        )
    colors += f"\n[WM]\nactiveBackground={rgb(header)}\nactiveForeground={rgb(fg)}\ninactiveBackground={rgb(base)}\ninactiveForeground={rgb(muted)}\n"
    write(style / "colors", colors)
    fallback = "breeze-dark" if dark else "default"
    write(
        style / "plasmarc",
        f"[Settings]\nfallbackTheme={fallback}\n\n[ContrastEffect]\nenabled=true\ncontrast=0.25\nintensity=1.0\nsaturation={0 if mono else 1.25}\n\n[AdaptiveTransparency]\nenabled=false\n",
    )
    tint = "#" + header
    frost = variant.collection == "Frost"
    for folder, alpha in [
        ("", 0.32 if frost else 0.46),
        ("opaque", 1),
        ("translucent", 0.24 if frost else 0.36),
    ]:
        widgets = style / folder / "widgets"
        write(
            widgets / "panel-background.svg",
            surface([(s, tint, 16, alpha, False) for s in ("", "floating-")], 5),
        )
        write(
            widgets / "background.svg",
            surface([("", tint, 10, max(0.77 if frost else 0.91, alpha), False)], 7),
        )
        write(
            style / folder / "dialogs/background.svg",
            surface([("", tint, 12, max(0.82 if frost else 0.92, alpha), False)], 8),
        )
    tasks = []
    for prefix in ("", "west-"):
        for state, col, alpha in [
            ("normal", link, 0.001),
            ("focus", link, 0.21),
            ("hover", hover, 0.8),
            ("minimized", link, 0.07),
            ("attention", link if mono else "e58036", 0.6),
            ("progress", link, 0.35),
        ]:
            tasks.append(
                (
                    prefix + state + "-",
                    "#" + col,
                    10,
                    alpha,
                    state in ("normal", "minimized", "focus"),
                )
            )
    write(style / "widgets/tasks.svg", surface(tasks, 5))
    write(
        laf / "contents/defaults",
        f"""[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme={scheme}

[kdeglobals][Icons]
Theme={icon}

[plasmarc][Theme]
name={theme}

[kwinrc][org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze

[ksplashrc][KSplash]
Engine=KSplashQML
Theme={package}
""",
    )
    write(
        laf / "contents/layouts/org.kde.plasma.desktop-layout.js",
        layout(variant),
    )
    splash = laf / "contents/splash"
    top, bottom = startup or (
        ("#412239", "#35284b") if dark else ("#ffe1fa", "#c8beff")
    )
    qml = (
        (HERE / "Splash.qml")
        .read_text()
        .replace("@BACKGROUND@", bottom)
        .replace("@TOP@", top)
        .replace("@INK@", "#" + fg)
    )
    write(splash / "Splash.qml", monochrome(qml) if mono else qml)
    write(
        splash / "images/grid.svg",
        (assets / "icons" / icon / f"scalable/apps/{variant.launcher}.svg").read_text(),
    )


if __name__ == "__main__":
    for variant in VARIANTS:
        build_icons(variant)
        desktop(variant)
