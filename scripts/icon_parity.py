"""Complete standalone KDE icon themes using the Tanux catalog and local SVG masters."""

import argparse
import configparser
import os
import re
from functools import cache
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / "assets/icons"
REF = ROOT / "cx-frost"
MARK = "<!-- Tanux icon_parity.py -->"
GRID = {
    "cx-frost",
    "org.kde.plasma.kickoff",
    "com.system76.CosmicAppLibrary",
    "cx-simple",
    "cx-toka",
    "cx-skeu",
    "cx-splash",
    "agy-plush",
    "agy-toka",
}
FOLDERS = [
    "desktop",
    "documents",
    "downloads",
    "music",
    "pictures",
    "videos",
    "projects",
]

# Accent midtones keep the white foreground readable, especially at dock size.
ACCENTS = {
    "github": "#495668",
    "brave-browser": "#ed5522",
    "docker": "#097cdd",
    "vscode": "#147bc5",
    "slack": "#702d71",
    "figma": "#453e62",
    "obsidian": "#7841d9",
    "Alacritty": "#e65552",
    "firefox": "#e35036",
    "chrome": "#13775c",
    "chromium": "#477acd",
    "google-chrome": "#167979",
    "org.kde.isoimagewriter": "#4064be",
    "wezterm": "#5550c4",
    "knotes": "#d57f19",
    "org.kde.konqueror": "#215faf",
    "konqueror": "#215faf",
    "wireshark": "#05789c",
}

# The regular and symbolic desktop IDs must point to the same application.
APP_IDS = {
    "code": "vscode",
    "code-oss": "vscode",
    "codium": "vscode",
    "com.vscodium.codium": "vscode",
    "com.visualstudio.code": "code",
    "org.wezfurlong.wezterm": "wezterm",
    "com.alacritty.Alacritty": "Alacritty",
    "org.wireshark.Wireshark": "wireshark",
    "marknote": "knotes",
    "org.kde.marknote": "knotes",
    "isoimagewriter": "org.kde.isoimagewriter",
    "org.mozilla.firefox": "firefox",
    "org.chromium.Chromium": "chromium",
    "chromium-browser": "chromium",
    "com.google.Chrome": "google-chrome",
    "google-chrome-stable": "google-chrome",
}


def paths(theme):
    return {p.relative_to(theme).as_posix(): p for p in theme.rglob("*.svg")}


def index(theme):
    data = configparser.ConfigParser(interpolation=None)
    data.optionxform = str
    data.read(theme / "index.theme")
    return data


def update_index(theme):
    original = (theme / "index.theme").read_text()
    fields = index(theme)
    ref = index(REF)
    dirs = ref["Icon Theme"]["Directories"]
    if theme.name in ("cx-b2f", "cx-b2f-dark", "cx-dark", "cx-light", "cx-transparent", "cx-flow"):
        dirs += ",16x16/preferences,22x22/preferences,scalable/preferences"
        ref.read(ROOT / "b2f-new/index.theme")
    text = re.sub(
        r"^Directories=.*", "Directories=" + dirs, original, flags=re.MULTILINE
    )
    if not fields["Icon Theme"].get("FollowsColorScheme"):
        text = text.replace("Directories=", "FollowsColorScheme=true\nDirectories=", 1)
    for key in dirs.split(","):
        if key not in fields:
            text += f"\n[{key}]\n" + "".join(f"{k}={v}\n" for k, v in ref[key].items())
    if text != original:
        (theme / "index.theme").write_text(text)


def grid():
    return "".join(
        f'<rect x="{x}" y="{y}" width="5" height="5" rx="1.5" fill="currentColor"/>'
        for x in (2, 9.5, 17)
        for y in (2, 9.5, 17)
    )


# Font-independent silhouettes for types previously sharing a generic glyph.
FILE_MARKS = {
    "application-javascript": "M5 6H10V15C10 20 3 20 3 16M21 7C19 4 14 5 14 8Q14 10 17.5 11.5T21 15C21 19 16 20 13.5 17",
    "application-json": "M9 3Q6 3 6 6V9Q6 12 3 12Q6 12 6 15V18Q6 21 9 21M15 3Q18 3 18 6V9Q18 12 21 12Q18 12 18 15V18Q18 21 15 21M12 9V9.4M12 15V15.4",
    "text-css": "M10 3L6 21M18 3L14 21M4 9H21M3 15H20",
    "text-html": "M8 6L2 12L8 18M16 6L22 12L16 18",
    "text-x-cmake": "M12 2L2 21H22ZM12 2L13 14L2 21M13 14L22 21",
    "application-x-rpm": "M3 7L12 2L21 7V17L12 22L3 17ZM3 7L12 12L21 7M12 12V22M7.5 4.5L16.5 9.5V13",
    "x-office-document": "M5 2H14L19 7V22H5ZM14 2V7H19M8.5 11L10 17L12 13L14 17L15.5 11",
    "preferences-desktop-theme": "M4 3H17V9H4ZM17 6H21V12L11 14V17M10 17H12V22H10Z",
}
SNAKE = "M7 6V5Q7 1.5 12 1.5T17 5V8Q17 11 14 11H10Q5 11 5 16Q1 16 1 12Q1 7.5 5 7.5H12V6ZM9 4a1 1 0 1 0 2 0a1 1 0 1 0-2 0"


@cache
def glyph(cat, name):
    if name == "weather-snow":
        return (
            '<path d="M6 15C0 15 0 7 6 7C8 0 17 1 18 7C24 7 24 15 18 15Z" fill="currentColor" opacity=".4"/>'
            '<path d="M12 12V22M7.7 14.5L16.3 19.5M7.7 19.5L16.3 14.5" fill="none" stroke="currentColor" stroke-width="1.85"/>'
        )
    if name == "weather-few-clouds-night":
        return (
            '<path d="M6 20C0 20 0 12 5 12C6 5 16 4 17 11C24 11 24 20 18 20Z" fill="currentColor" opacity=".44"/>'
            '<path d="M17 1.5A5.7 5.7 0 0 0 23 9A6.4 6.4 0 1 1 17 1.5Z" fill="currentColor"/>'
        )
    if name in FILE_MARKS:
        return f'<path d="{FILE_MARKS[name]}" stroke="currentColor" stroke-width="2.2" fill="none"/>'
    if name == "text-x-python":
        return (
            f'<path d="{SNAKE}" fill="currentColor" fill-rule="evenodd"/>'
            f'<path d="{SNAKE}" transform="rotate(180 12 12)" fill="currentColor" opacity=".62" fill-rule="evenodd"/>'
        )
    if name.startswith("microphone-sensitivity-") and name.split("-")[-1] in (
        "low",
        "medium",
        "high",
    ):
        level = {"low": 1, "medium": 2, "high": 3}[name.split("-")[-1]]
        return (
            '<rect x="4.5" y="2" width="8" height="13" rx="4" fill="currentColor"/>'
            '<path d="M1.5 11a7 7 0 0 0 14 0M8.5 18V22M5 22H12" stroke="currentColor" stroke-width="2" fill="none"/>'
            + "".join(
                f'<rect x="18" y="{15 - i * 5}" width="5" height="3" rx="1" fill="currentColor" opacity="{1 if i < level else 0.22}"/>'
                for i in range(3)
            )
        )
    if name in ("chromium", "org.chromium.Chromium", "chromium-browser"):
        return (
            '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.9"/>'
            '<circle cx="12" cy="12" r="4" fill="currentColor"/>'
            '<path d="M12 8H21M8.5 14L3.7 6M15.5 14L11 22" stroke="currentColor" stroke-width="1.9" fill="none"/>'
        )
    if name == "org.kde.isoimagewriter":
        return (
            '<circle cx="9.5" cy="10" r="8" fill="currentColor" opacity=".4"/>'
            '<path d="M12 10a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0Z M16 12V8H20V12" stroke="currentColor" stroke-width="1.8" fill="none"/>'
            '<path fill="currentColor" fill-rule="evenodd" d="M14 12H22V20Q22 22 20 22H16Q14 22 14 20ZM17 18V20H19V18Z"/>'
        )
    if name in GRID:
        return grid()
    if name == "network-wired":
        cat = "status"
    src = REF / "22x22" / cat / (name + "-symbolic.svg")
    svg = src.read_text()
    body = (
        svg.split('<g class="ColorScheme-Text"', 1)[1]
        .split(">", 1)[1]
        .rsplit("</g>", 1)[0]
        .strip()
    )
    if 'viewBox="0 0 24 24"' not in svg or "currentColor" not in body:
        raise ValueError(src)
    return body


def svg(name, size, body, view="0 0 24 24"):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="{view}" stroke-linejoin="round" stroke-linecap="round">\n'
        f"{MARK}\n<title>{name}</title>\n{body}\n</svg>\n"
    )


def adaptive(name, size, body, theme):
    dark = theme.endswith("-dark")
    ink = (
        ("#eeeeee" if dark else "#373737")
        if "-mono" in theme
        else ("#f8faff" if dark else "#333849")
    )
    return svg(
        name,
        size,
        f'<style id="current-color-scheme">.ColorScheme-Text {{color:{ink};}}</style>\n'
        f'<g class="ColorScheme-Text" color="{ink}">{body}</g>',
    )


@cache
def hue(name, cat):
    # Reuse each application's accent, independent of the destination material.
    if name in ACCENTS:
        return ACCENTS[name]
    source = REF / "scalable" / cat / (name + ".svg")
    if source.is_file():
        colors = re.findall(
            r'<stop[^>]*stop-color="(#[a-fA-F0-9]{6})"', source.read_text()
        )

        # Prefer saturated stops over highlights and reflected light.
        def chroma(col):
            rgb = bytes.fromhex(col[1:])
            return max(rgb) - min(rgb)

        if colors:
            col = max(colors, key=chroma)
            if chroma(col) > 50:
                r, g, b = bytes.fromhex(col[1:])
                luma = 0.21 * r + 0.72 * g + 0.07 * b
                return tint(col, 0, max(0, 1 - 132 / luma))
    return "#4587d4"


def tint(color, end, t):
    return (
        "#"
        + bytes(round(v * (1 - t) + t * end) for v in bytes.fromhex(color[1:])).hex()
    )


def gradient(a, b):
    return f'<defs><linearGradient id="paint" x1="0" y1="0" x2=".18" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'


def design_mark(name):
    # Separate lobes retain the brand silhouettes at 24 px.
    if name == "figma":
        return (
            '<path fill="#ff6a41" d="M12 1H8.4a3.65 3.65 0 0 0 0 7.3H12Z"/>'
            '<path fill="#ff968b" d="M12 1H15.6a3.65 3.65 0 0 1 0 7.3H12Z"/>'
            '<path fill="#bb8bff" d="M12 8.3H8.4a3.65 3.65 0 0 0 0 7.3H12Z"/>'
            '<circle cx="15.65" cy="11.95" r="3.65" fill="#43cdff"/>'
            '<path fill="#31e3ad" d="M12 15.6H8.35A3.65 3.65 0 1 0 12 19.25Z"/>'
        )
    return "".join(
        f'<g fill="{color}" transform="rotate({i * 90} 12 12)">'
        '<rect x="7.1" y="1" width="4.3" height="10.4" rx="2.15"/>'
        '<path d="M5.4 11.4H3.25A2.15 2.15 0 1 1 5.4 9.25Z"/></g>'
        for i, color in enumerate(["#47e4ff", "#50e4ab", "#ffce56", "#ff538c"])
    )


def painted(theme, cat, name):
    body = glyph(cat, name)
    accent = hue(name, cat)
    dark = theme.endswith("-dark")
    ink = "#ffffff"
    if "-mono" in theme:
        accent = "#6c6c6c" if dark else "#878787"
    shade = tint(accent, 0, 0.55)
    pale = tint(accent, 255, 0.47)
    # Each family keeps its own silhouette, edge treatment and contrast.
    if theme in ("cx-carbon", "cx-dune", "cx-signal"):
        sample = (ROOT / theme / "scalable/apps/system-file-manager.svg").read_text()
        plate = sample.split('<g fill="none" stroke=')[0].split(">", 1)[1]
        if theme == "cx-carbon":
            plate = plate.replace("#95D9FF", pale)
            ink = "#effbff"
        elif theme == "cx-dune":
            ink = "#43291e"
        else:
            plate = plate.replace("#B9ADFF", pale)
        return svg(
            name,
            48,
            plate
            + f'<g transform="translate(11 11) scale(1.0833)" color="{ink}">{body}</g>',
            "-1.285 -1.285 50.57 50.57" if theme == "cx-carbon" else "0 0 48 48",
        )
    if theme.startswith("cx-toka"):
        shape = 'path d="M24 4L42 14V34L24 44L6 34V14Z"'
    elif theme in (
        "tanix-glass",
        "cx-carbon-hardware",
        "cx-skeu-dark",
        "cx-skeu-light",
        "cx-heritage",
    ):
        shape = 'circle cx="24" cy="24" r="19.6"'
    elif theme.startswith(
        ("cx-simple", "cx-skue", "cx-splash", "agy-plush", "tanix-icon-theme")
    ):
        shape = 'path d="M24 4C40 4 44 8 44 24S40 44 24 44 4 40 4 24 8 4 24 4Z"'
    else:
        shape = 'rect x="4.3" y="4.3" width="39.4" height="39.4" rx="10"'
    top, bottom = tint(accent, 255, 0.10), shade
    if theme.startswith("cx-simple"):
        top, bottom = ("#485068", "#171b26") if dark else ("#ffffff", "#e1e5eb")
        ink = pale if dark else tint(accent, 0, 0.36)
    elif theme.startswith("agy-toka"):
        top, bottom = ("#414752", "#171a23") if dark else ("#fafbfe", "#d3dbe4")
        ink = pale if dark else shade
    elif theme == "cx-heritage":
        top, bottom, ink = "#935c3f", "#472520", "#ffe6ad"
    elif theme in (
        "tanix-glass",
        "tanix-minimal-skue",
        "cx-skue-sqared-dark",
        "cx-skeu-dark",
    ):
        top, bottom, ink = tint(accent, 0, 0.51), "#121622", tint(accent, 255, 0.72)
    elif theme == "tanix-minimal":
        top = bottom = tint(accent, 0, 0.23)
    elif theme.startswith("cx-splash") and dark:
        top, bottom = tint(accent, 0, 0.26), tint(accent, 0, 0.74)
    plate = gradient(top, bottom)
    if theme != "tanix-minimal":
        plate += f'<{shape} fill="#101010" opacity=".22" transform="translate(0 1.2)"/>'
    plate += f'<{shape} fill="url(#paint)" stroke="{bottom}" stroke-width=".6"/>'
    if (
        theme.startswith(
            (
                "cx-splash",
                "agy-plush",
                "cx-skue",
                "tanix-icon-theme",
                "tanix-minimal-3d",
            )
        )
        or theme == "b2f"
    ):
        plate += f'<{shape} fill="none" stroke="#fff" opacity=".42" transform="translate(1.2 1.2) scale(.95)"/>'
        plate += '<path fill="#fff" opacity=".14" d="M9 13Q10 6 24 6T39 13Q35 18 24 17T9 13Z"/>'
    mark = body.replace('opacity="0.36"', 'opacity="0.60"')
    if name in ("figma", "slack") and "-mono" not in theme and theme != "cx-heritage":
        mark = design_mark(name)
    if theme.startswith(
        (
            "cx-skue",
            "agy-plush",
            "cx-skeu",
            "cx-dimensional",
            "cx-modern",
            "cx-carbon-hardware",
            "cx-heritage",
        )
    ):
        # Side falloff gives the plate a soft convex surface at large sizes.
        plate += '<defs><radialGradient id="lens" cx=".38" cy=".2" r=".82"><stop stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".19"/></radialGradient></defs>'
        plate += f'<{shape} fill="url(#lens)"/>'
    if theme not in ("tanix-minimal", "cx-simple", "agy-toka"):
        plate += f'<g transform="translate(10 11) scale(1.1667)" color="#101010" opacity=".23">{mark}</g>'
    return svg(
        name,
        48,
        plate
        + f'<g transform="translate(10 10) scale(1.1667)" color="{ink}">{mark}</g>',
        "0 0 48 48",
    )


def catalog():
    """Map each lookup to its local fallback. Keep name casing portable on APFS."""
    entries = paths(REF)
    targets = {}
    for key, p in entries.items():
        target = os.path.normpath(p.parent / os.readlink(p)) if p.is_symlink() else p
        targets[key] = Path(target).relative_to(REF).as_posix()
    # Include matching symbolics for legacy folders, MIME types and categories.
    keys = {key.lower(): key for key in entries}
    for key in sorted(entries):
        if key.startswith("small/") or key.endswith("-symbolic.svg"):
            continue
        alt = key[:-4] + "-symbolic.svg"
        if alt.lower() in keys:
            continue
        if key.endswith("/network-wired.svg"):
            target = key.split("/")[0] + "/status/network-wired-symbolic.svg"
        elif key.endswith("/inode-directory.svg"):
            target = key.split("/")[0] + "/places/folder-symbolic.svg"
        else:
            target = targets[key][:-4].removesuffix("-symbolic") + "-symbolic.svg"
        targets[alt] = keys.get(target.lower(), target)
    return targets


def relative_link(path, target):
    path.symlink_to(os.path.relpath(target, path.parent))


def replace_master(path, text):
    if path.is_symlink():
        path.unlink()
    elif path.exists() and path.read_text() == text:
        return
    path.write_text(text)


def render(theme, rel):
    size, cat, filename = rel.split("/")
    sym = filename.endswith("-symbolic.svg")
    name = filename.removesuffix(".svg").removesuffix("-symbolic")
    if size == "scalable" and not sym and cat not in ("actions", "status"):
        return painted(theme, cat, name)
    side = 24 if size == "scalable" else int(size.split("x")[0])
    return adaptive(name, side, glyph(cat, name), theme)


def refine_apps(theme, actual):
    for size in ("scalable", "16x16", "22x22"):
        for suffix in (".svg", "-symbolic.svg"):

            def app(name, size=size, suffix=suffix):
                return theme / actual[f"{size}/apps/{name}{suffix}".lower()]

            for name in (
                "Alacritty",
                "firefox",
                "google-chrome",
                "chromium",
                "wireshark",
                "org.kde.isoimagewriter",
            ):
                path = app(name)
                if (
                    path.is_symlink()
                    and path.resolve().stem.removesuffix("-symbolic").lower()
                    != name.lower()
                ):
                    replace_master(
                        path, render(theme.name, path.relative_to(theme).as_posix())
                    )
            # The old monochrome Chromium and Chrome drawings were identical.
            if size != "scalable" or suffix == "-symbolic.svg":
                for name in ("chromium", "org.chromium.Chromium", "chromium-browser"):
                    path = app(name)
                    if not path.is_symlink() and (
                        MARK in path.read_text()
                        or drawing(path) == drawing(app("com.google.Chrome"))
                    ):
                        replace_master(
                            path,
                            adaptive(
                                "chromium",
                                24 if size == "scalable" else int(size[:2]),
                                glyph("apps", "chromium"),
                                theme.name,
                            ),
                        )
            for alias, master in APP_IDS.items():
                path, target = app(alias), app(master)
                if path.is_symlink() and path.resolve() != target.resolve():
                    path.unlink()
                    relative_link(path, target)


def restore_states(theme):
    # A repeated cloud, crescent or microphone obscures a change of state.
    for size in ("scalable", "16x16", "22x22", "32x32"):
        for name in (
            "weather-showers",
            "weather-snow",
            "weather-storm",
            "weather-overcast",
            "weather-clear-night",
            "weather-few-clouds-night",
            "microphone-sensitivity-low",
            "microphone-sensitivity-medium",
            "microphone-sensitivity-high",
        ):
            rel = f"{size}/status/{name}.svg"
            path = theme / rel
            symbolic = path.with_name(name + "-symbolic.svg")
            if not path.exists():
                continue
            if (
                name.startswith("microphone-")
                or theme.name.startswith("agy-")
                or name == "weather-snow"
                or name.endswith("night")
                or path.resolve().stem.removesuffix("-symbolic") != name
            ):
                replace_master(path, render(theme.name, rel))
                if symbolic.is_file() and (
                    not symbolic.is_symlink() or symbolic.resolve() != path
                ):
                    symbolic.unlink()
                    relative_link(symbolic, path)
    if theme.name.startswith("agy-"):
        for name in ("knotes", "konqueror"):
            for size in ("scalable", "16x16", "22x22"):
                rel = f"{size}/apps/{name}.svg"
                replace_master(theme / rel, render(theme.name, rel))


def adapt_symbols(theme, names):
    for rel in sorted(names):
        if not rel.endswith("-symbolic.svg"):
            continue
        path = theme / rel
        if "currentColor" in path.read_text():
            continue
        if path.stem.removesuffix("-symbolic") in GRID:
            grid_path = path.with_name("cx-frost-symbolic.svg")
            if path != grid_path:
                replace_master(
                    grid_path,
                    render(theme.name, grid_path.relative_to(theme).as_posix()),
                )
                path.unlink()
                relative_link(path, grid_path)
                continue
        replace_master(path, render(theme.name, rel))


def complete(theme, targets):
    files = paths(theme)
    actual = {rel.lower(): rel for rel in files}
    update_index(theme)
    for directory in index(theme)["Icon Theme"]["Directories"].split(","):
        (theme / directory).mkdir(parents=True, exist_ok=True)
    for key, base in targets.items():
        rel = actual.get(key.lower(), key)
        path = theme / rel
        if rel in files and (path.is_symlink() or MARK not in path.read_text()[:400]):
            continue
        target = actual.get(base.lower(), base)
        if rel != target and rel not in files:
            relative_link(path, theme / target)
        else:
            replace_master(path, render(theme.name, rel))
    actual.update({key.lower(): key for key in targets if key.lower() not in actual})
    refine_apps(theme, actual)
    restore_states(theme)
    for size in ("16x16", "22x22", "scalable"):
        for name in (*FILE_MARKS, "text-x-python"):
            cat = "categories" if name == "preferences-desktop-theme" else "mimetypes"
            rel = f"{size}/{cat}/{name}-symbolic.svg"
            replace_master(theme / rel, render(theme.name, rel))
    adapt_symbols(theme, actual.values())
    return len(targets) - len(files)


@cache
def check_svg(data):
    el = ET.fromstring(data)
    if el.tag != "{http://www.w3.org/2000/svg}svg" or not el.get("viewBox"):
        raise ValueError("Missing SVG viewBox")
    ids = [item.get("id") for item in el.iter() if "id" in item.attrib]
    if len(ids) != len(set(ids)) or set(re.findall(r"url\(#([^)]+)\)", data)) - set(
        ids
    ):
        raise ValueError("Duplicate or missing SVG paint")
    if any(node.tag.endswith(("}image", "}script")) for node in el.iter()):
        raise ValueError("Non-vector content")


def drawing(path):
    return re.sub(r"<title>.*?</title>|\s+", "", path.read_text())


def linux_names(files):
    # Match the case-sensitive aliases created in tanux-branding.spec.
    names = set(files)
    for size in ("16x16", "22x22", "scalable"):
        for suffix in (".svg", "-symbolic.svg"):
            for first, second in (
                ("Alacritty", "alacritty"),
                ("org.gnome.Clocks", "org.gnome.clocks"),
            ):
                a, b = (f"{size}/apps/{name}{suffix}" for name in (first, second))
                if a not in names and b not in names:
                    raise ValueError(("Missing desktop ID", a))
                names.update((a, b))
    return names


def verify(theme, required):
    files = paths(theme)
    names = linux_names(files)
    if names != required or len(files) != len({key.lower() for key in required}):
        raise ValueError((theme.name, "coverage", sorted(names ^ required)[:10]))
    meta = index(theme)
    dirs = meta["Icon Theme"]["Directories"].split(",")
    if len(dirs) != len(set(dirs)) or set(dirs) != {k.rsplit("/", 1)[0] for k in files}:
        raise ValueError((theme.name, "directory inventory"))
    for d in dirs:
        if meta[d]["Context"] != index_context(d) or not int(meta[d]["Size"]):
            raise ValueError((theme.name, d))
    for rel, path in files.items():
        if rel.endswith("-symbolic.svg") and "currentColor" not in path.read_text():
            raise ValueError(("non-adaptive symbolic icon", path))
        if path.is_symlink():
            chain = set()
            while path.is_symlink():
                if path in chain:
                    raise ValueError(("cycle", path))
                chain.add(path)
                link = os.readlink(path)
                target = os.path.normpath(os.path.join(os.path.dirname(rel), link))
                if os.path.isabs(link) or target not in files:
                    raise ValueError(("invalid alias", path, link))
                path = files[target]
                rel = target
        else:
            data = path.read_text()
            try:
                check_svg(data)
            except ValueError as error:
                raise ValueError(path) from error
            if "-mono" in theme.name:
                for color in re.findall(r"(?<!url\()#([0-9A-Fa-f]{6})\b", data):
                    if len(set(bytes.fromhex(color))) != 1:
                        raise ValueError((path, color))
    checks = {
        "scalable/places": ["folder-" + n for n in FOLDERS],
        "scalable/apps": [
            "dolphin",
            "firefox",
            "kate",
            "konsole",
            "kcalc",
            "spectacle",
            "systemsettings",
        ],
    }
    for size in ("scalable", "16x16", "22x22", "32x32"):
        checks[f"{size}/status"] = [
            "weather-clear",
            "weather-clear-night",
            "weather-few-clouds-night",
            "weather-showers",
            "weather-snow",
            "weather-storm",
            "weather-overcast",
            "microphone-sensitivity-muted",
            "microphone-sensitivity-low",
            "microphone-sensitivity-medium",
            "microphone-sensitivity-high",
            "audio-volume-muted",
            "audio-volume-low",
            "audio-volume-medium",
            "audio-volume-high",
        ]
        if size != "32x32":
            checks.setdefault(f"{size}/apps", []).extend(
                [
                    "org.kde.marknote",
                    "org.kde.ark",
                    "org.wireshark.Wireshark",
                    "com.alacritty.Alacritty",
                    "org.wezfurlong.wezterm",
                    "com.google.Chrome",
                    "org.chromium.Chromium",
                ]
            )
    for size in ("scalable", "16x16", "22x22"):
        checks[f"{size}/mimetypes"] = [
            n + "-symbolic"
            for n in (*FILE_MARKS, "text-x-python", "text-x-source")
            if not n.startswith("preferences-")
        ]
    for group, names in checks.items():
        seen = {}
        for n in names:
            art = drawing(theme / group / (n + ".svg"))
            if art in seen:
                raise ValueError((theme.name, group, n, seen[art], "duplicate drawing"))
            seen[art] = n
    return sum(not x.is_symlink() for x in files.values())


@cache
def index_context(d):
    if d.endswith("/preferences"):
        return "Preferences"
    return index(REF)[d]["Context"]


@cache
def extended_paths():
    """Additional lookups used by B2F New, excluding Linux case variants."""
    return (set(paths(ROOT / "b2f-new")) | set(paths(ROOT / "cx-b2f-dark"))) - linux_names(catalog())


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--check", action="store_true", help="Validate without modifying the themes"
    )
    args = cli.parse_args()
    themes = sorted(t for t in ROOT.iterdir() if (t / "index.theme").is_file())
    targets = catalog()
    required = linux_names(targets)
    for theme in themes:
        # Dedicated generators own their full artwork; avoid generic overwrites.
        dedicated = theme.name in ("cx-b2f", "cx-b2f-dark", "cx-dark", "cx-light", "cx-transparent", "cx-flow", "ag-dark", "ag-light", "ag-glass", "agy-flow", "agy-flow-wire", "agy-flow-nordic", "agy-flow-neon")
        new = 0 if args.check or dedicated else complete(theme, targets)
        extra = extended_paths() if theme.name in ("cx-b2f", "cx-b2f-dark", "cx-dark", "cx-light", "cx-transparent", "cx-flow") else set()
        masters = verify(theme, required | extra)
        print(
            f"{theme.name:25} {masters:4} SVGs + {len(targets) + len(extra) - masters:4} aliases ({new} added)",
            flush=True,
        )
    print(
        f"{len(themes)} themes, {len(targets)} shared lookup paths ({len(required)} on Linux)"
    )


if __name__ == "__main__":
    main()
