"""Generate both CX-B2F KDE themes and package complete Linux archives."""

import argparse
import json
import os
import re
import tarfile
from pathlib import Path

import applications
import art
import catalog as ip

SOURCE = Path(__file__).parent
SYMBOLS = set((SOURCE / "symbols.txt").read_text().splitlines())

OUT = ip.ROOT.parents[1] / "build/cx-b2f"
THEMES = ("cx-b2f", "cx-b2f-dark")
FAMILIES = ("apps", "places", "mimetypes", "devices", "categories")
APERTURE = '<path fill="currentColor" fill-rule="evenodd" d="M12 1L21.5 6.5V17.5L12 23L2.5 17.5V6.5ZM12 7L7.7 9.5V14.5L12 17L16.3 14.5V9.5Z"/>'
# One eight-tooth wheel, with a clear aperture down to panel size.
GEAR = (
    '<path fill="currentColor" fill-rule="evenodd" d="M10 1H14L14.6 4L16 4.6L18.5 3L21 5.5L19.4 8L20 9.4L23 10V14L20 14.6L19.4 16L21 18.5L18.5 21L16 19.4L14.6 20L14 23H10L9.4 20L8 19.4L5.5 21L3 18.5L4.6 16L4 14.6L1 14V10L4 9.4L4.6 8L3 5.5L5.5 3L8 4.6L9.4 4Z'
    'M12 7.5A4.5 4.5 0 1 0 12 16.5A4.5 4.5 0 1 0 12 7.5Z"/>'
)
EXTRA_SYMBOLS = {
    "systemsettings-symbolic": GEAR,
    "mark-location-symbolic": '<path fill="currentColor" fill-rule="evenodd" d="M12 23C8 18 3.5 14 3.5 9.5A8.5 8.5 0 1 1 20.5 9.5C20.5 14 16 18 12 23ZM12 6A3.5 3.5 0 1 0 12 13A3.5 3.5 0 1 0 12 6Z"/>',
    "emblem-music-symbolic": '<path fill="currentColor" d="M8 5L21 2V16A4 3.5 0 1 1 18 12.6V7L11 8.5V19A4 3.5 0 1 1 8 15.6Z"/>',
    "applications-system-symbolic": ip.glyph("apps", "systemsettings"),
}
# Additional internal names used by B2F New for device and document families.
MIME = {
    "archive": "package-x-generic",
    "audio": "audio-x-generic",
    "cert": "application-pgp-keys",
    "code": "text-x-source",
    "database": "application-x-sqlite3",
    "doc": "x-office-document",
    "exec": "application-x-executable",
    "font": "font-x-generic",
    "image": "image-x-generic",
    "iso": "application-x-cd-image",
    "package": "application-x-rpm",
    "pdf": "application-pdf",
    "sheet": "x-office-spreadsheet",
    "shell": "text-x-script",
    "slide": "x-office-presentation",
    "text": "text-x-generic",
    "video": "video-x-generic",
}
DEV = {
    "audio": "audio-speakers",
    "battery": "battery",
    "camera": "camera-web",
    "cpu": "cpu",
    "display": "computer",
    "drive": "drive-harddisk",
    "input": "input-keyboard",
    "network": "network-wired",
    "optical": "media-optical",
    "phone": "phone",
    "printer": "printer",
    "usb": "drive-removable-media-usb",
}
APP_LINKS = {
    "b2f-new": "start-here-kde-plasma",
    "plasmashell": "start-here-kde-plasma",
    "kde": "plasmashell",
    "kde-frameworks": "plasmashell",
    "org.kde.xwaylandvideobridge": "camera-photo",
    "org.kde.plasma.kickoff": "start-here-kde-plasma",
    "org.fedoraproject.AnacondaInstaller": "anaconda",
    "emojier": "preferences-desktop-emoticons",
    "ibus": "emojier",
    "ibus-setup": "systemsettings",
    "system-user-prompt": "dialog-password",
    "media-optical-audio": "multimedia-player",
    "input-keyboard": "../devices/input-keyboard",
    "map-globe": "org.kde.marble.desktop",
    "plasma-search": "utilities-search",
    "koko": "preferences-desktop-wallpaper",
    "audio-player": "multimedia-player",
    "utilities-terminal-emulator": "utilities-terminal",
    "org.kde.konqueror": "internet-web-browser",
    "org.kde.crow-translate": "crow-translate",
    "teams-for-linux": "teams",
    "com.github.IsmaelMartinez.teams_for_linux": "teams",
    "notion-app": "notion",
    "org.chromium.Chromium": "chromium",
    "chromium-browser": "chromium",
    "com.google.Chrome": "google-chrome",
    "google-chrome-stable": "google-chrome",
    "org.mozilla.firefox": "firefox",
}


def metadata(theme):
    dark = theme.endswith("-dark")
    base = ip.ROOT / ("cx-frost-dark" if dark else "cx-frost")
    text = (base / "index.theme").read_text()
    text = text.replace("Name=CX Frost", "Name=CX-B2F").replace(
        "Example=cx-frost", "Example=start-here-kde-plasma"
    )
    text = re.sub(
        "Comment=.*",
        "Comment=Graphite, polished steel and enamel with adaptive Plasma symbols",
        text,
    )
    extra = [f"{size}/preferences" for size in ("16x16", "22x22", "scalable")]
    text = re.sub(r"(?m)^Directories=.*", lambda m: m[0] + "," + ",".join(extra), text)
    for d in extra:
        size = d.split("/")[0]
        if size == "scalable":
            text += f"\n[{d}]\nSize=48\nContext=Preferences\nType=Scalable\nMinSize=24\nMaxSize=512\n"
        else:
            text += (
                f"\n[{d}]\nSize={size.split('x')[0]}\nContext=Preferences\nType=Fixed\n"
            )
    return text


def symbolic(theme, key, size, body):
    return ip.adaptive(key, size, body, theme).replace(ip.MARK + "\n", "")


def small_control(theme, name):
    # Preserve the cutouts in the smaller controls when the outer shape uses
    # dark text ink. The large controls sit on colored enamel instead.
    body = art.preference(name)
    dark = theme.endswith("-dark")
    if name == "jetbrains":
        return body.replace("currentColor", "#eef1fa").replace(
            "#1a1d24", "currentColor" if not dark else "#424764"
        )
    if name == "preferences-desktop-font-installer":
        return body.replace("#202334", "currentColor").replace(
            "#3853dd", "#97aaff" if dark else "#3853dd"
        )
    if name == "tools-check-spelling":
        return body.replace("#b8ffda", "#b8ffda" if dark else "#168349")
    if name == "lighttable":
        return body.replace("#27325c", "#818dcc")
    if not dark:
        body = re.sub(
            r"#(?:3e4453|4e5569|223181|202e78|252831|30354b|2a2442|1c213e|292d46|262b44)",
            "#edf0fc",
            body,
        )
        body = re.sub(r"#(?:3e58e2|3048c5|2d44bb|5d38d1)", "#9fafff", body)
    return body


# The launcher pins use the twelve approved study illustrations. Keep the
# small symbolic controls separate from the full-size application artwork.
DOCK_ART = {
    "firefox": "web",
    "elisa": "music",
    "haruna": "videos",
    "thunderbird": "mail",
}
TRAY = json.loads((SOURCE / "tray.json").read_text())


def tray_icon(theme, size, body):
    # The original tray paths use a 16px grid with 3px margins at 22px.
    pixels = 32 if size in ("scalable", "32x32") else int(size.split("x")[0])
    transform = {16: "translate(0 0)", 22: "translate(3 3)", 32: "translate(4 4) scale(1.5)"}[pixels]
    ink = "#eef1fa" if theme.endswith("-dark") else "#313544"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{pixels}" height="{pixels}" '
        f'viewBox="0 0 {pixels} {pixels}" fill="none" stroke-linecap="round" stroke-linejoin="round">\n'
        f'<style id="current-color-scheme">.ColorScheme-Text {{color:{ink};}} '
        '.ColorScheme-Highlight {color:#3b8eea;} .ColorScheme-NegativeText {color:#ef5350;}</style>\n'
        f'<g class="ColorScheme-Text" color="{ink}" transform="{transform}">{body}</g>\n</svg>\n'
    )


def design(theme, rel, base):
    size, cat, filename = rel.rsplit("/", 2)
    name = filename[:-4]
    pixels = 24 if size == "scalable" else int(size.split("x")[0].split("/")[-1])

    if size == "scalable" and cat == "apps" and name in DOCK_ART:
        return art.master(DOCK_ART[name])
    # Larger sizes previously routed both strong and excellent to full bars.
    if (cat == "status" and size in ("32x32", "scalable")
            and name.removesuffix("-symbolic") == "network-wireless-signal-strong"):
        return Path(size) / cat / "network-wireless-80-symbolic.svg"
    if cat == "status" and base == rel and name.removesuffix("-symbolic") in TRAY:
        return tray_icon(theme, size, TRAY[name.removesuffix("-symbolic")])

    def link(target):
        return Path(size) / cat / (target + ".svg")

    if cat == "apps" and name.removesuffix("-symbolic") in applications.NAMES:
        key = applications.NAMES[name.removesuffix("-symbolic")]
        if size.startswith("small/"):
            return Path(f"{pixels}x{pixels}/apps/{key}-symbolic.svg")
        if size == "scalable" and not name.endswith("-symbolic"):
            return applications.artwork(key) if key == name else link(key)
        if name == key + "-symbolic":
            return symbolic(theme, key, pixels, applications.SYMBOLS[key])
        return link(key + "-symbolic")
    if cat == "preferences":
        return link("../apps/" + name)
    if cat == "apps" and name in APP_LINKS and not size.startswith("small"):
        return link(APP_LINKS[name])
    if cat == "apps" and size in ("16x16", "22x22") and name in ip.GRID:
        return symbolic(theme, name, pixels, ip.grid())
    if name in EXTRA_SYMBOLS:
        return symbolic(theme, name, pixels, EXTRA_SYMBOLS[name])
    if name in ("start-here-kde-plasma-symbolic", "org.kde.plasma.kickoff-symbolic"):
        return symbolic(theme, name, pixels, APERTURE)
    if cat == "devices" and name.startswith("_b2f_dev_"):
        return link(DEV[name[9:]])
    if cat == "devices" and name == "media-optical-audio":
        return link("media-optical")
    if cat == "mimetypes" and name.startswith("_b2f_mime_"):
        return link(MIME[name[10:]])
    if cat == "mimetypes" and base is None:
        return link(
            "application-x-cd-image"
            if any(t in name for t in (".efi.", "disk-image"))
            else "application-pgp-keys"
        )
    if base is None:
        if cat != "apps":
            raise ValueError(rel)
        if size == "scalable":
            return art.illustration(cat, name)
        return symbolic(theme, name, pixels, small_control(theme, name))
    if base != rel:
        return Path(base)
    if size == "scalable" and cat in FAMILIES and not name.endswith("-symbolic"):
        return art.illustration(cat, name)
    if rel in SYMBOLS:
        key = name.removesuffix("-symbolic")
        if key in ("chromium-browser", "org.chromium.Chromium"):
            key = "chromium"
        return symbolic(theme, key, pixels, ip.glyph(cat, key))
    # The shared symbolic catalog already supplies the KDE ColorScheme-Text geometry.
    data = (ip.REF / rel).read_text().replace(ip.MARK + "\n", "")
    ink = "#eef1fa" if theme.endswith("-dark") else "#313544"
    return re.sub(
        r'(?<![-\w])(color: *|color=")#[a-fA-F0-9]{6}', lambda m: m[1] + ink, data
    )


def content(theme, rel, base):
    result = design(theme, rel, base)
    if isinstance(result, Path):
        return Path(os.path.normpath(result))
    for color in re.findall(r'(?:fill|stroke|stop-color)="(#[^"]+)"', result):
        if not re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", color):
            raise ValueError((rel, "invalid SVG paint", color))
    if "currentColor" in result:
        return result.replace("#333849", "#313544").replace("#f8faff", "#eef1fa")
    return result


def install(path, value, root, check):
    if isinstance(value, Path):
        dest = os.path.relpath(root / value, path.parent)
        if path.is_symlink() and os.readlink(path) == dest:
            return
    elif not path.is_symlink() and path.is_file() and path.read_text() == value:
        return
    if check:
        raise ValueError(f"Outdated: {path}")
    path.parent.mkdir(exist_ok=True, parents=True)
    if path.is_symlink() or isinstance(value, Path):
        path.unlink(missing_ok=True)
    if isinstance(value, Path):
        path.symlink_to(dest)
    else:
        path.write_text(value)


def pack(theme, files, required):
    OUT.mkdir(exist_ok=True, parents=True)
    by_case = {k.lower(): k for k in files}
    archive = OUT / (theme.name + ".tar.gz")
    with tarfile.open(archive, "w:gz", compresslevel=6) as tar:
        tar.add(theme, arcname=theme.name)
        for key in sorted(required - files.keys()):
            alias = tarfile.TarInfo(theme.name + "/" + key)
            alias.type = tarfile.SYMTYPE
            alias.linkname = Path(by_case[key.lower()]).name
            tar.addfile(alias)
    with tarfile.open(archive) as tar:
        entries = {m.name: m for m in tar if not m.isdir()}
        assert set(entries) == {
            theme.name + "/" + k for k in required | {"index.theme"}
        }
        for rec in entries.values():
            if rec.issym():
                target = os.path.normpath(
                    os.path.join(os.path.dirname(rec.name), rec.linkname)
                )
                assert target in entries, (rec.name, target)
    print(archive)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--pack", action="store_true")
    args = parser.parse_args()
    if applications.SYMBOLS.keys() != applications.APPS.keys():
        raise ValueError("Each application needs a matching panel symbol")
    shared = ip.catalog()
    keys = shared.keys() | set((SOURCE / "extra-paths.txt").read_text().splitlines())
    keys |= applications.paths()
    required = ip.linux_names(keys)
    if args.check:
        for other in sorted(ip.ROOT.iterdir()):
            if other.name in THEMES or not (other / "index.theme").is_file():
                continue
            missing = ip.paths(other).keys() - required
            if missing:
                raise ValueError(("missing lookups from", other.name, sorted(missing)))
    for name in THEMES:
        root = ip.ROOT / name
        install(root / "index.theme", metadata(name), root, args.check)
        for rel in sorted(keys):
            value = content(name, rel, shared.get(rel))
            if isinstance(value, Path) and value.as_posix() not in keys:
                raise ValueError((rel, value))
            install(root / rel, value, root, args.check)
        masters = ip.verify(root, required)
        for folder, suffix in (
            ("scalable", ""),
            ("16x16", "-symbolic"),
            ("22x22", "-symbolic"),
        ):
            app_dir = root / folder / "apps"
            for alias, key in applications.NAMES.items():
                path = app_dir / (alias + ".svg")
                if path.resolve() != app_dir / (key + suffix + ".svg"):
                    raise ValueError(("wrong desktop icon", path, key))
            drawings = {
                ip.drawing(app_dir / (key + ".svg")) for key in applications.APPS
            }
            if len(drawings) != len(applications.APPS):
                raise ValueError(("duplicate application artwork", app_dir))
        for key, artwork in art.APPROVED.items():
            assert (root / "scalable/apps" / (key + ".svg")).read_text() == art.master(
                artwork
            )
        print(
            name,
            masters,
            "masters,",
            len(keys) - masters,
            "aliases,",
            len(required),
            "Linux lookups",
            flush=True,
        )
        if args.pack:
            pack(root, ip.paths(root), required)


if __name__ == "__main__":
    main()
