"""Additional Tanux application IDs, pixel sizes and KDE panel states for Frost."""

import os
import re
from pathlib import Path

from art import color, g
from frost_art import launcher
from frost_marks import INK, box, circle, controls, dot, launchers, line, status

from build import assets, write

EXTRA = {
    "32x32/actions": "Actions",
    "32x32/status": "Status",
    "small/16/apps": "Applications",
    "small/22/apps": "Applications",
    "small/16/places": "Places",
    "small/22/places": "Places",
}


def index(text):
    text = re.sub(
        r"^Directories=.*",
        lambda m: m[0] + "," + ",".join(EXTRA),
        text,
        flags=re.MULTILINE,
    )
    for directory, context in EXTRA.items():
        size = re.search(r"\d+", directory)[0]
        text += f"\n[{directory}]\nSize={size}\nContext={context}\nType=Fixed\n"
    return text


def link(path, target):
    # Keep links relative and inside one installable theme. Flatten chains when
    # duplicating an existing alias in another icon context.
    name = os.path.relpath(target.resolve(strict=True), path.parent)
    if path.is_symlink():
        if os.readlink(path) == name:
            return
        path.unlink()
    path.parent.mkdir(exist_ok=True, parents=True)
    path.symlink_to(name)


def resized(src, size):
    return re.sub(
        r'width="\d+" height="\d+"',
        f'width="{size}" height="{size}"',
        src.read_text(),
        count=1,
    )


def adaptive(name, body, size, fg):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" stroke-linecap="round" stroke-linejoin="round">
<title>{name}</title>
<style id="current-color-scheme">.ColorScheme-Text {{color:{fg};}}</style>
<g class="ColorScheme-Text" color="{fg}">{body}</g>
</svg>
"""


def face(name, hue, back, front, v):
    # Use a user-space gradient so even perfectly vertical or horizontal strokes
    # have a well-defined paint box in Qt SVG.
    back = back.replace(INK, color("glass"))
    accent = "ink" if v.mono or hue == "ice" else hue
    front = front.replace(INK, color(accent))
    body = g(back + front, "translate(50 50) scale(3.1) translate(-12 -12)")
    return re.sub(
        r'<linearGradient id="(' + accent + '|glass)" [^>]*>',
        r'<linearGradient id="\1" gradientUnits="userSpaceOnUse" x1="4" y1="2" x2="18" y2="21">',
        launcher(name, hue, body, v),
    )


def mobile_apps():
    # Frost-specific launchers outside the shared set of small CX symbols.
    return {
        "dropbox": line(
            "M3 8L7 5L11 8L7 11ZM13 8L17 5L21 8L17 11ZM3 15L7 12L11 15L7 18ZM13 15L17 12L21 15L17 18ZM9 20L12 22L15 20",
            1.7,
        ),
        "google-drive": line(
            "M9 3H15L23 16L19 21H5L1 16ZM5 21L15 3M9 3L19 21M1 16H23", 1.6
        ),
        "instagram": g(box(), "", 0.36) + circle(12, 12, 4) + dot(18, 6, 1.3),
        "notion": g(box(), "", 0.36) + line("M7 18V6L17 18V6", 2.6),
        "crow-translate": g(box(2, 3, 13, 13, 3) + box(12, 11, 10, 10, 3), "", 0.36)
        + line("M5 13L8 6L11 13M6 11H10M14 14H20M18 14L15 19M16 16L19 19", 1.55),
        "reddit": g(box(2, 7, 20, 15, 7), "", 0.36)
        + line("M12 7L14 2L20 4M9 17Q12 19 15 17")
        + dot(8, 13)
        + dot(16, 13)
        + dot(20, 4, 2),
        "teams": g(dot(13, 6, 4) + dot(20, 7, 2.6) + box(7, 11, 16, 10, 4), "", 0.4)
        + line("M2 10H12M7 10V20", 3),
        "youtube": g(box(1, 5, 22, 14, 4), "", 0.36) + line("M10 9L15 12L10 15Z", 2.4),
        "ticktick": circle(12, 12, 9) + line("M7 11L11 15L21 4", 2.5),
        "whatsapp": line("M3 21L4 16A9.5 9.5 0 1 1 8 20Z") + line("M8 8Q9 15 16 16", 3),
        "soundcloud": line("M2 13V16M6 10V16M10 7V16", 2.5)
        + box(13, 10, 10, 7, 3)
        + dot(16, 10, 3),
    }


def apps(dest, v, fg):
    large = dest / "scalable/apps"
    custom = launchers()
    symbols = mobile_apps()
    for name, (hue, back, front) in custom.items():
        write(large / f"{name}.svg", face(name, hue, back, front, v))
        symbols[name] = g(back, "", 0.36) + front
    for row in Path(__file__).with_name("frost_aliases.txt").read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        master, *aliases = row.split()
        for alias in aliases:
            link(large / f"{alias}.svg", large / f"{master}.svg")
    same = {
        "org.kde.crow-translate": "crow-translate",
        "org.gnome.Todo": "ticktick",
        "org.kde.marknote-tasks": "ticktick",
        "notion-app": "notion",
        "teams-for-linux": "teams",
        "com.github.IsmaelMartinez.teams_for_linux": "teams",
        "cx-simple": "cx-frost",
        "cx-skeu": "cx-frost",
        "audio-player": "multimedia-player",
        "youtube-music": "multimedia-player",
    }
    for size in (16, 22):
        small = dest / f"{size}x{size}/apps"
        for name, body in symbols.items():
            target = small / f"{name}-symbolic.svg"
            write(target, adaptive(name, body, size, fg))
            link(small / f"{name}.svg", target)
        for item in large.glob("*.svg"):
            if item.stem.endswith("-symbolic"):
                continue
            master = item.resolve(strict=True).stem
            name = same.get(master, master)
            if item.stem != name:
                link(small / item.name, small / f"{name}.svg")
            symbolic = small / f"{item.stem}-symbolic.svg"
            if not symbolic.exists() or symbolic.is_symlink():
                link(symbolic, small / item.name)
    for item in (dest / "22x22/apps").glob("*-symbolic.svg"):
        source = item.resolve(strict=True)
        master = source.stem.removesuffix("-symbolic")
        target = large / f"{master}-symbolic.svg"
        if master == item.stem.removesuffix("-symbolic"):
            write(target, resized(source, 24))
    for item in (dest / "22x22/apps").glob("*-symbolic.svg"):
        master = item.resolve(strict=True).stem.removesuffix("-symbolic")
        if master != item.stem.removesuffix("-symbolic"):
            link(large / item.name, large / f"{master}-symbolic.svg")


def places(dest):
    names = {
        "folder": "default-folder folder-blue folder-open",
        "folder-development": "folder-git",
        "folder-favorites": "folder-bookmark folder-bookmarks folder-important",
        "folder-games": "folder-steam",
        "folder-locked": "folder-vault",
        "folder-remote": "folder-sftp folder-ssh",
        "folder-system": "folder-root",
        "user-home": "folder-home",
        "user-trash": "emptytrash gnome-stock-trash",
        "user-trash-full": "gnome-stock-trash-full",
        "../devices/drive-harddisk": "drive-harddisk",
        "../devices/drive-optical": "drive-cdrom drive-optical media-optical",
        "../devices/drive-removable-media-usb": "drive-removable-media drive-removable-media-usb",
        "../devices/network-server": "network-server",
    }
    for size in ("16x16", "22x22", "scalable"):
        root = dest / size
        folder = root / "places"
        for master, aliases in names.items():
            for alias in aliases.split():
                link(folder / f"{alias}.svg", folder / f"{master}.svg")
        if size != "scalable":
            for cat in ("places", "mimetypes"):
                link(root / cat / "inode-directory.svg", folder / "folder.svg")
            link(root / "devices/network-wired.svg", root / "status/network-wired.svg")


def indicators(dest, fg):
    aliases = {
        "audio-volume-high": "audio-volume",
        "audio-volume-muted": "audio-volume-muted-rtl",
        "../devices/audio-input-microphone": "audio-input-microphone",
        "battery-profile-performance": "power-profile-performance",
        "battery-profile-powersave": "power-profile-power-saver",
        "brightness-high": "brightness high-brightness video-display-brightness",
        "brightness-low": "low-brightness",
        "camera-on": "camera-web",
        "camera-off": "camera-disabled",
        "caps-lock-on": "input-caps-on",
        "device-notifier": "drive-removable-media media-removable",
        "../devices/input-keyboard": "input-keyboard preferences-desktop-keyboard",
        "../actions/media-playback-pause": "media-playback-pause media-playback-paused",
        "../actions/media-playback-start": "media-playback-start media-playback-playing",
        "../actions/media-playback-stop": "media-playback-stop media-playback-stopped",
        "network-bluetooth": "bluetooth preferences-system-bluetooth",
        "network-bluetooth-inactive": "bluetooth-inactive bluetooth-disabled",
        "network-flightmode-on": "airplane-mode",
        "network-mobile-100": "network-mobile-available",
        "network-wired": "network-wired-activated",
        "network-wired-disconnected": "network-disconnect network-unavailable",
        "network-wireless-disconnected": "network-wireless-off",
        "network-wireless-100": "network-wireless",
        "notifications-disabled": "notification-disabled",
        "notification-active": "notification-new",
        "notifications": "notification-inactive notification-progress-inactive",
        "redshift-status-day": "night-light-day",
        "redshift-status-on": "night-light",
        "redshift-status-off": "night-light-disabled",
        "speedometer": "power-profile-balanced",
        "update-high": "security-update",
        "update-low": "update system-software-update",
        "weather-showers": "weather-showers-scattered",
        "../apps/klipper": "klipper",
    }
    for i in range(0, 101, 10):
        for suffix in ("", "-charging"):
            aliases[f"battery-level-{i}{suffix}"] = f"battery-{i:03d}{suffix}"
    for i in (0, 20, 40, 60, 75, 80, 100):
        aliases[f"network-wireless-{i}"] = (
            aliases.get(f"network-wireless-{i}", "")
            + f" network-wireless-connected-{i:02d}"
        )
    for size in (16, 22, 24):
        root = dest / ("scalable" if size == 24 else f"{size}x{size}")
        for cat, marks in (("actions", controls()), ("status", status())):
            for name, body in marks.items():
                target = root / cat / f"{name}-symbolic.svg"
                write(target, adaptive(name, body, size, fg))
                link(root / cat / f"{name}.svg", target)
        for master, others in aliases.items():
            directory = root / "status"
            target = directory / f"{master}-symbolic.svg"
            for alias in others.split():
                for suffix in ("", "-symbolic"):
                    link(directory / f"{alias}{suffix}.svg", target)


def expand(dest, v, fg):
    apps(dest, v, fg)
    places(dest)
    # Provide scalable symbolic lookups without substituting a color tile.
    for cat in ("devices", "emblems", "places"):
        large = dest / "scalable" / cat
        masters = {}

        def is_alias(item, large=large):
            return (large / item.name.replace("-symbolic.svg", ".svg")).is_symlink()

        # Prefer the canonical desktop name when two small symbols have the
        # same drawing, e.g. folder-cloud and folder-nextcloud.
        for item in sorted(
            (dest / "22x22" / cat).glob("*-symbolic.svg"),
            key=lambda p: (is_alias(p), p.name),
        ):
            data = resized(item, 24)
            key = re.sub(r"<title>.*?</title>", "", data)
            target = large / item.name
            if key not in masters:
                masters[key] = target
                write(target, data)
            else:
                if (
                    target.is_file()
                    and not target.is_symlink()
                    and target.read_text() == data
                ):
                    target.unlink()
                link(target, masters[key])
    indicators(dest, fg)
    for cat in ("actions", "status"):
        large = dest / "scalable" / cat
        medium = dest / "32x32" / cat
        for item in large.glob("*.svg"):
            if not item.is_symlink():
                write(medium / item.name, resized(item, 32))
        for item in large.glob("*.svg"):
            if item.is_symlink():
                real = item.resolve(strict=True)
                target = medium / real.name
                if real.parent != large:
                    write(target, resized(real, 32))
                if target.name != item.name:
                    link(medium / item.name, target)
    for directory in EXTRA:
        if not directory.startswith("small/"):
            continue
        _, size, cat = directory.split("/")
        for item in (assets / "icons/b2f" / directory).glob("*.svg"):
            master = "Alacritty.svg" if item.name == "alacritty.svg" else item.name
            link(dest / directory / item.name, dest / f"{size}x{size}" / cat / master)
