"""CX-B2F lookup rules, SVG geometry and validation for the Tanux icon catalog."""

import configparser
import os
import re
from functools import cache
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2] / "assets/icons"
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
def paths(theme):
    return {p.relative_to(theme).as_posix(): p for p in theme.rglob("*.svg")}


def index(theme):
    data = configparser.ConfigParser(interpolation=None)
    data.optionxform = str
    data.read(theme / "index.theme")
    return data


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
    # Map editor aliases and individual panel states consistently even when
    # rebuilding against an older version of the shared Frost catalog.
    with (Path(__file__).parent / "aliases.tsv").open() as aliases:
        for row in aliases:
            key, target = row.rstrip().split("\t")
            targets[key] = target
    return targets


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
        checks[f"{size}/status"].extend(
            f"network-wireless-signal-{level}"
            for level in ("none", "weak", "ok", "good", "strong", "excellent")
        )
        checks[f"{size}/status"].extend(f"battery-level-{n}" for n in range(0, 101, 10))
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
