"""Build and package the CX Frost family from its vector masters and the Tanux index."""

import os
import re

import frost_coverage
from art import g, l, p, r, rot, scale, shift
from frost_art import (
    applications,
    disk,
    folder,
    launcher,
    pane,
    panel,
    ring,
    services,
    svg,
)
from library import documents
from package import pack
from variants import Variant

from build import assets, desktop, folder_mark, glyph, write

FROST = [
    Variant(dark, mono, "Frost") for mono in (False, True) for dark in (False, True)
]
DOCS = documents()
HUE = {
    "leather": "amber",
    "copper": "amber",
    "peach": "amber",
    "jade": "mint",
    "indigo": "violet",
    "purple": "violet",
    "pink": "rose",
    "ocean": "blue",
    "ruby": "red",
    "gray": "ice",
    "ink": "ice",
    "steel": "ice",
    "lake": "aqua",
}


def symbol(mark, paint, width=64, x=50, y=50):
    # Paint the 24-unit toolbar contour inside a frosted face. Solid ink also
    # keeps zero-height strokes visible in renderers with object-box gradients.
    return g(
        mark.replace("currentColor", paint),
        f"translate({x} {y}) scale({width / 24:.5f}) translate(-12 -12)",
    )


def ink(v):
    return (
        ("#fafafa" if v.dark else "#383838")
        if v.mono
        else ("#f8faff" if v.dark else "#35394c")
    )


def place(name, key, v):
    if name.startswith("folder"):
        role = name.removeprefix("folder-")
        tone = {
            "music": "rose",
            "pictures": "violet",
            "videos": "blue",
            "documents": "aqua",
            "downloads": "mint",
            "favorites": "red",
            "templates": "gold",
            "games": "amber",
            "desktop": "blue",
            "publicshare": "mint",
            "projects": "violet",
            "archive": "amber",
            "mail": "aqua",
            "cloud": "blue",
            "locked": "gold",
            "encrypted": "amber",
            "sync": "aqua",
            "upload": "mint",
            "new": "mint",
        }.get(role, "ice")
        badge = ""
        if role != "folder":
            mark = folder_mark(role, key)
            dark_badge = (
                v.dark
                if tone == "ice" or v.mono
                else tone in {"aqua", "gold", "mint", "amber"}
            )
            badge = symbol(mark, "#232323" if dark_badge else "#ffffff", 36, y=59.5)
        return tone, folder(badge, "sheet" if v.mono or tone == "ice" else tone)
    if name == "user-home":
        shape = "M17 46L50 17L83 46H76V79H24V46Z"
        return "gold", pane(shape) + scale(
            pane(shape, "ink" if v.mono else "gold"), 0.74
        ) + scale(pane(shape, "milk"), 0.44)
    if name.startswith("user-trash"):
        lid = panel(21, 25, 58, 6, 3, "ink") + panel(40, 18, 20, 7, 3)
        fill = ""
        if name.endswith("full"):
            lid = rot(shift(lid, 2, -4), -14)
            fill = rot(panel(30, 32, 37, 38, 4, "rose"), 13)
        return "ice", fill + pane("M25 35H75L69 80H31Z") + lid + l(
            "M39 44L41 70M50 44V70M61 44L59 70", "ink", 3
        )
    return "ice", symbol(glyph(key), ink(v), 68)


def document(name, key, v):
    mat, mark = DOCS[name]
    accent = HUE.get(mat, mat)
    if name == "application-x-rpm":
        mark = p("M3 5L12 1L21 5V18L12 23L3 18Z", "glass", "currentColor", 1.7) + l(
            "M12 5V16M8 12L12 16L16 12", "currentColor", 2.2
        )
    d = "M20 17Q20 9 28 9H57L80 32V83Q80 91 72 91H28Q20 91 20 83Z"
    paper = p(d, "#34363d" if v.dark else "#e2e5ed", "#92959c", 1) + pane(d)
    paper += pane("M57 9V25Q57 32 64 32H80Z", "ink" if v.mono else accent)
    paper += symbol(
        (mark or glyph(key)).replace("#86ff94", "currentColor"), ink(v), 47, y=58
    )
    return accent, paper


def object_art(name, cat, key, v):
    if cat == "places":
        return place(name, key, v)
    if cat == "mimetypes":
        return document(name, key, v)
    if name == "preferences-desktop-theme":
        return "violet", disk(39, 40, 19, "rose") + disk(61, 40, 19, "gold") + disk(
            50, 61, 19, "blue"
        )
    if name == "media-optical":
        return "ice", disk(50, 50, 31) + ring(50, 50, 13, 5, "ink") + disk(
            50, 50, 7, "milk"
        )
    if name == "camera-video":
        return "ice", panel(17, 29, 43, 42, 9, "ink") + pane(
            "M64 42L77 31Q83 27 83 35V65Q83 73 77 69L64 58Z"
        )
    if name == "input-mouse":
        return "ice", panel(29, 17, 42, 66, 20) + panel(47, 26, 6, 13, 3, "ink") + l(
            "M30 46H70", ink(v), 2
        )
    if name == "audio-speakers":
        return "ice", panel(27, 18, 46, 64, 8) + disk(50, 33, 6, "ink") + disk(
            50, 59, 14, "sheet"
        ) + disk(50, 59, 6, "milk")
    if name == "audio-headphones":
        return "ice", l("M21 58V46A29 29 0 0 1 79 46V58", "glass", 6) + panel(
            15, 46, 17, 29, 7, "ink"
        ) + panel(68, 46, 17, 29, 7, "ink")
    mark = glyph(key)
    mark = re.sub(
        r'<path [^>]*opacity="0.36"[^>]*/>',
        lambda m: (
            m[0]
            .replace('fill="currentColor"', 'fill="url(#glass)"')
            .replace('opacity="0.36"', 'opacity="1"')
        ),
        mark,
    )
    return "ice", symbol(mark, ink(v), 69)


def icons(v):
    base = assets / "icons" / Variant(v.dark, v.mono).icon
    dest = base.with_name(v.icon)
    idx = (
        (base / "index.theme")
        .read_text()
        .replace("Example=cx-splash", "Example=cx-frost")
    )
    idx = re.sub("^Name=.*", "Name=" + v.title, idx, flags=re.MULTILINE)
    idx = re.sub(
        "^Comment=.*",
        "Comment=Etched glass icons and adaptive panel symbols for Plasma",
        idx,
        flags=re.MULTILINE,
    )
    write(dest / "index.theme", frost_coverage.index(idx))
    apps = applications(v) | services(v)
    for name, (accent, body) in apps.items():
        write(dest / f"scalable/apps/{name}.svg", launcher(name, accent, body, v))
    for src in sorted(base.rglob("*.svg")):
        rel = src.relative_to(base)
        size, cat, _ = rel.parts
        out = dest / rel
        name = src.stem
        if src.is_symlink():
            # Frost provides a dedicated master in place of Splash's terminal alias.
            if cat == "apps" and name.removesuffix("-symbolic") == "Alacritty":
                continue
            target = os.readlink(src)
            if target == "cx-splash.svg":
                target = "cx-frost.svg"
            out.parent.mkdir(parents=True, exist_ok=True)
            if out.is_symlink():
                if os.readlink(out) == target:
                    continue
                out.unlink()
            out.symlink_to(target)
            continue
        if size == "scalable" and cat == "apps":
            if name not in apps:
                raise ValueError(name)
            continue
        if (
            size == "scalable"
            and cat in ("places", "mimetypes", "categories", "devices")
            and not name.endswith("-symbolic")
        ):
            key = base / f"22x22/{cat}/{name}-symbolic.svg"
            if name == "network-wired":
                key = base / "22x22/status/network-wired-symbolic.svg"
            hue, body = object_art(name, cat, key, v)
            result = svg(name, hue, body, v, tile=cat != "mimetypes")
        elif name == "cx-splash":
            result = (
                (dest / "scalable/apps/cx-frost.svg")
                .read_text()
                .replace('="48"', f'="{size.split("x")[0]}"', 2)
            )
            write(out.with_name("cx-frost.svg"), result)
        else:
            # Keep symbolic KDE CSS and all state-specific contours.
            result = (
                src.read_text().replace("#382a41", ink(v)).replace("#f8f1ff", ink(v))
            )
            if name.removesuffix("-symbolic") == "system-file-manager":
                i = result.index(">", result.index('<g class="ColorScheme-Text"')) + 1
                result = (
                    result[:i]
                    + g(p("M2 19V5H9L12 8H22V19Z"), "", 0.42)
                    + r(2, 10, 20, 11, 2, "currentColor")
                    + result[result.rindex("</g>") :]
                )
        write(out, result)
    frost_coverage.expand(dest, v, ink(v))


if __name__ == "__main__":
    for v in FROST:
        icons(v)
        palette = (
            "202127 17181d 303139 2a2b33 f4f6fe bdc0ce 3e5288 b5ccff 394666"
            if v.dark
            else "eff1f6 fcfdff e8eaf1 e3e6ed 292e3f 555d73 435997 344f96 ced9f3"
        )
        startup = ("#292c35", "#101117") if v.dark else ("#f3f5fb", "#b7bece")
        desktop(
            v,
            palette=None if v.mono else palette,
            description="Frosted glass icons and a compact floating dock",
            startup=startup,
        )
    required = {
        icon.relative_to(theme)
        for theme in (assets / "icons").iterdir()
        if not theme.name.startswith("cx-frost") and (theme / "index.theme").is_file()
        for icon in theme.rglob("*.svg")
    }
    pack(FROST, assets.parent / "build/cx-frost-kde.tar.gz", required)
