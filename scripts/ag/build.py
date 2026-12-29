"""Build, validate, and package the AG KDE Plasma 6 theme family (ag-dark, ag-light, ag-glass)."""

import argparse
import json
import math
import os
import re
import sys
import tarfile
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import art  # noqa: E402
import icon_parity as ip  # noqa: E402


@dataclass(frozen=True)
class ThemeSpec:
    id: str
    title: str
    scheme: str
    comment: str
    description: str
    dark: bool
    glass: bool
    wallpaper: str
    # base view button header fg muted accent link hover
    palette: str
    splash_top: str
    splash_bot: str
    panel_alpha: float
    translucent_alpha: float
    rim_color: str
    rim_alpha: float


SPECS = [
    ThemeSpec(
        id="ag-dark",
        title="AG Dark",
        scheme="AGDark",
        comment="Tactile monochrome obsidian, pebbled leather, and brushed gunmetal icons for KDE Plasma",
        description="Tactile monochrome obsidian icons, graphite Plasma style, and floating dock",
        dark=True,
        glass=False,
        wallpaper="tanux-ag-dark.jpg",
        palette="18191c 111215 26282d 1f2125 eff1f5 9ea4b0 4f545e c8ced8 34373e",
        splash_top="#23252a",
        splash_bot="#0d0e11",
        panel_alpha=0.82,
        translucent_alpha=0.68,
        rim_color="#747a86",
        rim_alpha=0.28,
    ),
    ThemeSpec(
        id="ag-light",
        title="AG Light",
        scheme="AGLight",
        comment="Tactile monochrome alabaster, bead-blasted aluminum, and brushed titanium icons for KDE Plasma",
        description="Tactile monochrome alabaster icons, silver Plasma style, and floating dock",
        dark=False,
        glass=False,
        wallpaper="tanux-ag-light.jpg",
        palette="eceef2 f7f8fa e1e4ea e6e8ed 24272d 5c626d 545963 32363e d3d7df",
        splash_top="#f7f8fa",
        splash_bot="#d4d8e0",
        panel_alpha=0.82,
        translucent_alpha=0.68,
        rim_color="#ffffff",
        rim_alpha=0.72,
    ),
    ThemeSpec(
        id="ag-glass",
        title="AG Glass",
        scheme="AGGlass",
        comment="Transparent optical crystal glass, frosted panes, and refractive icons for KDE Plasma",
        description="Translucent crystal glass icons, frosted slate Plasma style, and floating dock",
        dark=True,
        glass=True,
        wallpaper="tanux-ag-glass.jpg",
        palette="18212b 111820 24313f 1d2834 f2f6fa 9fb0c0 3f6278 c6e4f2 2f4254",
        splash_top="#223647",
        splash_bot="#0c131b",
        panel_alpha=0.34,
        translucent_alpha=0.22,
        rim_color="#ffffff",
        rim_alpha=0.42,
    ),
]


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        path.unlink()
    if path.is_file() and path.read_text() == text:
        return
    path.write_text(text)


def link_rel(path: Path, target: Path):
    dest = os.path.relpath(target, path.parent)
    if path.is_symlink() and os.readlink(path) == dest:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() or path.exists():
        path.unlink()
    path.symlink_to(dest)


def index_theme(spec: ThemeSpec) -> str:
    ref = (ASSETS / "icons/cx-frost/index.theme").read_text()
    inherits = "breeze-dark,breeze,hicolor" if spec.dark else "breeze,hicolor"
    text = re.sub(r"^Name=.*", f"Name={spec.title}", ref, flags=re.MULTILINE)
    text = re.sub(r"^Comment=.*", f"Comment={spec.comment}", text, flags=re.MULTILINE)
    text = re.sub(r"^Inherits=.*", f"Inherits={inherits}", text, flags=re.MULTILINE)
    text = re.sub(
        r"^Example=.*", "Example=start-here-kde-plasma", text, flags=re.MULTILINE
    )
    if "FollowsColorScheme=" not in text:
        text = text.replace("Directories=", "FollowsColorScheme=true\nDirectories=", 1)
    return text


def adaptive_svg(spec: ThemeSpec, rel: str) -> str:
    """Render 16/22/32/symbolic adaptive KDE icons with currentColor CSS."""
    ink = art.PALETTES[spec.id]["ink"]
    size, cat, filename = rel.rsplit("/", 2)
    name = filename.removesuffix(".svg").removesuffix("-symbolic")
    pixels = 24 if size == "scalable" else int(size.split("x")[0].split("/")[-1])
    # Use crisp Tanux hexagonal aperture for launcher symbolics
    if name in ("start-here-kde-plasma", "org.kde.plasma.kickoff", "tanux-logo", spec.id):
        body = (
            '<path fill="currentColor" fill-rule="evenodd" '
            'd="M12 1.5L21 6.7V17.3L12 22.5L3 17.3V6.7ZM12 6.8L7.6 9.4V14.6L12 17.2L16.4 14.6V9.4Z"/>'
        )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{pixels}" height="{pixels}" '
            f'viewBox="0 0 24 24" stroke-linejoin="round" stroke-linecap="round">\n'
            f"<title>{name}</title>\n"
            f'<style id="current-color-scheme">.ColorScheme-Text {{color:{ink};}}</style>\n'
            f'<g class="ColorScheme-Text" color="{ink}">{body}</g>\n</svg>\n'
        )
    # Reuse the verified Tanux symbolic/small catalog geometry with AG ink
    src = ip.REF / rel
    if src.is_file() and not src.is_symlink():
        data = src.read_text().replace(ip.MARK + "\n", "")
        if "currentColor" in data:
            return re.sub(
                r'(?<![-\w])(color:\s*|color=")#[0-9a-fA-F]{6}',
                lambda m: m[1] + ink,
                data,
            )
    body = ip.glyph(cat, name)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{pixels}" height="{pixels}" '
        f'viewBox="0 0 24 24" stroke-linejoin="round" stroke-linecap="round">\n'
        f"<title>{name}</title>\n"
        f'<style id="current-color-scheme">.ColorScheme-Text {{color:{ink};}}</style>\n'
        f'<g class="ColorScheme-Text" color="{ink}">{body}</g>\n</svg>\n'
    )


def build_icons(spec: ThemeSpec, shared: dict[str, str]):
    dest = ASSETS / "icons" / spec.id
    write(dest / "index.theme", index_theme(spec))

    # First materialize all master files, then relative symlinks.
    masters = {}
    aliases = {}
    for rel, target in sorted(shared.items()):
        # Ensure hero apps and distinct verification apps get their own master
        size, cat, filename = rel.rsplit("/", 2)
        stem = filename[:-4]
        is_sym = stem.endswith("-symbolic")
        base_name = stem.removesuffix("-symbolic")
        force_master = (
            size == "scalable"
            and not is_sym
            and cat == "apps"
            and base_name in art.HERO_APPS
        ) or (
            size == "scalable"
            and not is_sym
            and cat == "places"
            and base_name in ("folder-" + f for f in ip.FOLDERS)
        )
        if rel == target or force_master:
            masters[rel] = rel
        else:
            aliases[rel] = target

    for rel in sorted(masters):
        size, cat, filename = rel.rsplit("/", 2)
        stem = filename[:-4]
        is_sym = stem.endswith("-symbolic")
        base_name = stem.removesuffix("-symbolic")
        if size == "scalable" and not is_sym and cat not in ("actions", "status"):
            svg_text = art.render_scalable(spec.id, cat, base_name)
        else:
            svg_text = adaptive_svg(spec, rel)
        write(dest / rel, svg_text)

    for rel, target in sorted(aliases.items()):
        link_rel(dest / rel, dest / target)

    # Ensure distinct small/symbolic masters for icon_parity checks
    for size in ("16x16", "22x22", "scalable"):
        for name in (*ip.FILE_MARKS, "text-x-python"):
            cat = "categories" if name == "preferences-desktop-theme" else "mimetypes"
            rel = f"{size}/{cat}/{name}-symbolic.svg"
            write(dest / rel, adaptive_svg(spec, rel))
        for name in ("chromium", "org.chromium.Chromium", "chromium-browser"):
            rel = f"{size}/apps/{name}-symbolic.svg"
            if (dest / rel).exists() and not (dest / rel).is_symlink():
                write(dest / rel, adaptive_svg(spec, rel))

    for size in ("16x16", "22x22", "32x32", "scalable"):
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
            if (dest / rel).exists():
                write(dest / rel, adaptive_svg(spec, rel))
                sym = dest / f"{size}/status/{name}-symbolic.svg"
                if sym.exists():
                    link_rel(sym, dest / rel)

    # Ensure scalable/apps/chromium.svg & Alacritty & wezterm are distinct masters
    for app_name in (
        "Alacritty",
        "wezterm",
        "firefox",
        "google-chrome",
        "chromium",
        "wireshark",
        "org.kde.isoimagewriter",
        "knotes",
        "konqueror",
        "dolphin",
        "kate",
        "konsole",
        "kcalc",
        "spectacle",
        "systemsettings",
        "ark",
    ):
        for size in ("scalable", "16x16", "22x22"):
            for suffix in (".svg", "-symbolic.svg"):
                rel = f"{size}/apps/{app_name}{suffix}"
                path = dest / rel
                if path.exists() and path.is_symlink():
                    # Only unlink if pointing to a different app's master
                    resolved_stem = path.resolve().stem.removesuffix("-symbolic").lower()
                    if resolved_stem != app_name.lower():
                        if size == "scalable" and not suffix.startswith("-symbolic"):
                            write(path, art.render_scalable(spec.id, "apps", app_name))
                        else:
                            write(path, adaptive_svg(spec, rel))


# ---------------------------------------------------------------------------
# KDE Plasma 6 Desktop Theme (Plasma Style) + Global Theme (Look & Feel)
# ---------------------------------------------------------------------------


def rgb(hexcode: str) -> str:
    return ",".join(str(n) for n in bytes.fromhex(hexcode))


def frame_svg(prefix, color, radius, opacity, y, rim_color=None, rim_alpha=0.0, indicator=False):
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
    rim_edges = {
        "top": f"M{a} 2.5h24",
        "bottom": f"M{a} {end + r - 0.5}h24",
        "left": f"M2.5 {a}v24",
        "right": f"M{end + r - 0.5} {a}v24",
        "topleft": f"M2.5 {a}a{r - 0.5} {r - 0.5} 0 0 1 {r - 0.5} -{r - 0.5}",
        "topright": f"M{end} 2.5a{r - 0.5} {r - 0.5} 0 0 1 {r - 0.5} {r - 0.5}",
        "bottomleft": f"M2.5 {end}a{r - 0.5} {r - 0.5} 0 0 0 {r - 0.5} {r - 0.5}",
        "bottomright": f"M{end + r - 0.5} {end}a{r - 0.5} {r - 0.5} 0 0 1 -{r - 0.5} {r - 0.5}",
    }
    out = f'<g transform="translate(0 {y})" fill="{color}">\n'
    for name, d in parts.items():
        out += f'<g id="{prefix}{name}"><path d="{d}" opacity="{opacity}"/>'
        if rim_color and rim_alpha > 0 and name in rim_edges:
            out += (
                f'<path d="{rim_edges[name]}" fill="none" stroke="{rim_color}" '
                f'stroke-width="1" opacity="{rim_alpha}"/>'
            )
        if indicator and name == "bottom":
            out += f'<rect x="{a + 9}" y="{end + r - 4}" width="6" height="3" rx="1.5"/>'
        if indicator and name == "left":
            out += f'<rect x="3" y="{a + 6}" width="3" height="12" rx="1.5"/>'
        out += "</g>\n"
    return out + "</g>\n"


def surface_svg(parts, margin, rim_color=None, rim_alpha=0.0):
    h = 64 * len(parts)
    out = f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="{h}" viewBox="0 0 64 {h}">\n'
    for i, (prefix, col, radius, alpha, dash) in enumerate(parts):
        out += frame_svg(prefix, col, radius, alpha, i * 64, rim_color, rim_alpha, dash)
        for side in ("top", "bottom", "left", "right"):
            w, t = (2, margin) if side in ("top", "bottom") else (margin, 2)
            out += (
                f'<rect id="{prefix}hint-{side}-margin" x="57" y="{i * 64 + 1}" '
                f'width="{w}" height="{t}" opacity="0"/>\n'
            )
    return out + "</svg>\n"


def build_layout_js(spec: ThemeSpec) -> str:
    return f"""// {spec.title} Plasma 6 layout: slim top status bar + centered floating bottom dock
var old = panels();
for (var i = 0; i < old.length; i++) {{
  old[i].remove();
}}

// 1. Slim top status bar
var bar = new Panel;
bar.location = "top";
bar.height = 28;
bar.floating = false;
bar.hiding = "none";

var menu = bar.addWidget("org.kde.plasma.kickoff");
menu.currentConfigGroup = ["General"];
menu.writeConfig("icon", "start-here-kde-plasma-symbolic");
menu.writeConfig("useCustomButtonImage", true);
menu.writeConfig("customButtonImage", "start-here-kde-plasma-symbolic");
menu.reloadConfig();

bar.addWidget("org.kde.plasma.appmenu");
bar.addWidget("org.kde.plasma.panelspacer");

var tray = bar.addWidget("org.kde.plasma.systemtray");
tray.currentConfigGroup = ["General"];
tray.writeConfig("iconSpacing", 1);
tray.writeConfig("scaleIconsToFit", true);
tray.reloadConfig();

var clock = bar.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("showDate", true);
clock.writeConfig("dateDisplayFormat", 1);
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd, MMM d  ");
clock.reloadConfig();

// 2. Centered floating bottom dock
var dock = new Panel;
dock.location = "bottom";
dock.height = 58;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.hiding = "dodgewindows";

var launcher = dock.addWidget("org.kde.plasma.kickoff");
launcher.currentConfigGroup = ["General"];
launcher.writeConfig("icon", "start-here-kde-plasma");
launcher.writeConfig("useCustomButtonImage", true);
launcher.writeConfig("customButtonImage", "start-here-kde-plasma");
launcher.reloadConfig();

dock.addWidget("org.kde.plasma.marginsseparator");

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
  "applications:org.kde.dolphin.desktop",
  "applications:org.kde.konsole.desktop",
  "applications:org.mozilla.firefox.desktop",
  "applications:org.kde.kate.desktop",
  "applications:org.kde.plasma-systemmonitor.desktop",
  "applications:systemsettings.desktop"
]);
tasks.writeConfig("iconSpacing", 1);
tasks.writeConfig("maxStripes", 1);
tasks.writeConfig("groupingStrategy", 1);
tasks.writeConfig("launchersInGroup", true);
tasks.reloadConfig();

dock.addWidget("org.kde.plasma.marginsseparator");
dock.addWidget("org.kde.plasma.trash");

// 3. Matching {spec.title} wallpaper
if (typeof desktopsForActivity === "function") {{
  var desktopsArray = desktopsForActivity(currentActivity());
  for (var j = 0; j < desktopsArray.length; j++) {{
    var d = desktopsArray[j];
    d.wallpaperPlugin = "org.kde.image";
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    d.writeConfig("Image", "file:///usr/share/backgrounds/tanux/{spec.wallpaper}");
    d.writeConfig("FillMode", 2);
    d.reloadConfig();
  }}
}}
"""


def build_plasma(spec: ThemeSpec):
    style = ASSETS / "plasma/desktoptheme" / spec.id
    pkg_id = "org.tanux." + spec.id
    laf = ASSETS / "plasma/look-and-feel" / pkg_id

    plugin = {
        "Name": spec.title,
        "License": "MIT",
        "Version": "1.0.0",
        "Description": spec.description,
    }
    write(
        style / "metadata.json",
        json.dumps({"X-Plasma-API": "5.0", "KPlugin": dict(plugin, Id=spec.id)}, indent=2)
        + "\n",
    )
    write(
        laf / "metadata.json",
        json.dumps(
            {"KPackageStructure": "Plasma/LookAndFeel", "KPlugin": dict(plugin, Id=pkg_id)},
            indent=2,
        )
        + "\n",
    )

    base, view, button, header, fg, muted, accent, link, hover = spec.palette.split()
    colors = (
        f"[General]\nName={spec.title}\nColorScheme={spec.scheme}\nShadeSortColumn=true\n\n"
        f"[KDE]\ncontrast=5\n"
    )
    for role, bg in {
        "Window": base,
        "View": view,
        "Button": button,
        "Header": header,
        "Selection": accent,
        "Tooltip": header,
        "Complementary": "161a20" if spec.dark else "e0e3e9",
    }.items():
        inverse = role == "Selection"
        light_text = spec.dark or inverse
        entries = {
            "BackgroundNormal": bg,
            "BackgroundAlternate": bg if inverse else (button if bg != button else base),
            "ForegroundNormal": "ffffff" if inverse else fg,
            "ForegroundInactive": "d8dde6" if inverse else muted,
            "ForegroundActive": "ffffff" if inverse else link,
            "ForegroundLink": "ffffff" if inverse else link,
            "ForegroundVisited": "d8dde6" if inverse else muted,
            "ForegroundNegative": "ff8a8a" if light_text else "b3262e",
            "ForegroundPositive": "7ae3b5" if light_text else "146c4b",
            "ForegroundNeutral": "ffc978" if light_text else "8c5400",
            "DecorationFocus": link,
            "DecorationHover": link,
        }
        colors += f"\n[Colors:{role}]\n" + "".join(
            f"{k}={rgb(v)}\n" for k, v in entries.items()
        )
    colors += (
        f"\n[WM]\nactiveBackground={rgb(header)}\nactiveForeground={rgb(fg)}\n"
        f"inactiveBackground={rgb(base)}\ninactiveForeground={rgb(muted)}\n"
    )
    write(style / "colors", colors)

    fallback = "breeze-dark" if spec.dark else "default"
    saturation = 1.15 if spec.glass else 0.0
    contrast = 0.22 if spec.glass else 0.30
    write(
        style / "plasmarc",
        f"[Settings]\nfallbackTheme={fallback}\n\n"
        f"[ContrastEffect]\nenabled=true\ncontrast={contrast}\nintensity=1.0\nsaturation={saturation}\n\n"
        f"[AdaptiveTransparency]\nenabled={'true' if spec.glass else 'false'}\n",
    )

    tint = "#" + header
    for folder, alpha in [
        ("", spec.panel_alpha),
        ("opaque", 1.0),
        ("translucent", spec.translucent_alpha),
    ]:
        widgets = style / folder / "widgets"
        write(
            widgets / "panel-background.svg",
            surface_svg(
                [(s, tint, 16, alpha, False) for s in ("", "floating-")],
                6,
                spec.rim_color,
                spec.rim_alpha if alpha < 1 else 0.35,
            ),
        )
        write(
            widgets / "background.svg",
            surface_svg(
                [("", tint, 12, max(0.76 if spec.glass else 0.90, alpha), False)],
                7,
                spec.rim_color,
                spec.rim_alpha * 0.8,
            ),
        )
        write(
            style / folder / "dialogs/background.svg",
            surface_svg(
                [("", tint, 14, max(0.78 if spec.glass else 0.92, alpha), False)],
                8,
                spec.rim_color,
                spec.rim_alpha,
            ),
        )

    tasks = []
    for prefix in ("", "south-", "north-", "west-", "east-"):
        for state, col, alpha in [
            ("normal", link, 0.001),
            ("focus", link, 0.22),
            ("hover", hover, 0.65),
            ("minimized", link, 0.08),
            ("attention", link, 0.55),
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
    write(style / "widgets/tasks.svg", surface_svg(tasks, 5))

    write(
        laf / "contents/defaults",
        f"""[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme={spec.scheme}

[kdeglobals][Icons]
Theme={spec.id}

[plasmarc][Theme]
name={spec.id}

[kwinrc][org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze

[ksplashrc][KSplash]
Engine=KSplashQML
Theme={pkg_id}

[Wallpaper]
Image=file:///usr/share/backgrounds/tanux/{spec.wallpaper}
""",
    )
    write(laf / "contents/layouts/org.kde.plasma.desktop-layout.js", build_layout_js(spec))

    splash_tpl = (ROOT / "scripts/splash/Splash.qml").read_text()
    qml = (
        splash_tpl.replace("@BACKGROUND@", spec.splash_bot)
        .replace("@TOP@", spec.splash_top)
        .replace("@INK@", "#" + fg)
    )
    write(laf / "contents/splash/Splash.qml", qml)
    write(
        laf / "contents/splash/images/grid.svg",
        (ASSETS / "icons" / spec.id / "scalable/apps/start-here-kde-plasma.svg").read_text(),
    )


# ---------------------------------------------------------------------------
# 4K Wallpapers matching the three mockups (3840x2160)
# ---------------------------------------------------------------------------


def generate_wallpapers(force=False):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter

    w, h = 3840, 2160
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = xx / w
    ny = yy / h

    for spec in SPECS:
        out = ASSETS / "wallpapers" / spec.wallpaper
        if out.exists() and not force:
            continue
        rng = np.random.default_rng(abs(hash(spec.id)) % (2**32))
        # Architectural brushed diagonal planes
        diag1 = nx * 0.82 + ny * 0.58
        diag2 = nx * 0.55 - ny * 0.85
        plane1 = np.clip((diag1 - 0.52) * 3.5, 0, 1)
        plane2 = np.clip((diag2 + 0.12) * 4.0, 0, 1)
        ridge1 = np.exp(-((diag1 - 0.56) ** 2) / 0.00018)
        ridge2 = np.exp(-((diag2 + 0.10) ** 2) / 0.00022)
        # Fine diagonal brushed grain
        grain = rng.normal(0, 1, (h // 4, w // 4)).astype(np.float32)
        grain = np.repeat(np.repeat(grain, 4, axis=0), 4, axis=1)

        if spec.id == "ag-dark":
            base = 17 + 16 * (1 - ny) + 12 * plane1 - 9 * plane2
            glow = 22 * ridge1 + 14 * ridge2 + 1.8 * grain
            r = np.clip(base + glow, 8, 66)
            g = np.clip(base + glow + 1.0, 9, 68)
            b = np.clip(base + glow + 2.5, 11, 74)
            mark_hi = (92, 97, 106, 130)
            mark_lo = (12, 13, 16, 160)
        elif spec.id == "ag-light":
            base = 204 + 28 * (1 - ny) + 14 * plane1 - 16 * plane2
            glow = 20 * ridge1 - 12 * ridge2 + 1.5 * grain
            r = np.clip(base + glow, 168, 248)
            g = np.clip(base + glow + 1.0, 170, 249)
            b = np.clip(base + glow + 3.0, 174, 252)
            mark_hi = (255, 255, 255, 190)
            mark_lo = (128, 134, 146, 145)
        else:  # ag-glass
            ribbon1 = np.exp(-((ny - 0.36 - 0.16 * np.sin(nx * 3.8)) ** 2) / 0.012)
            ribbon2 = np.exp(-((ny - 0.62 + 0.14 * np.cos(nx * 3.1)) ** 2) / 0.016)
            base_r = 16 + 14 * (1 - ny) + 10 * plane1 + 36 * ribbon1 + 18 * ribbon2 + 1.2 * grain
            base_g = 26 + 22 * (1 - ny) + 12 * plane1 + 88 * ribbon1 + 44 * ribbon2 + 1.2 * grain
            base_b = 36 + 28 * (1 - ny) + 16 * plane1 + 98 * ribbon1 + 58 * ribbon2 + 1.4 * grain
            r = np.clip(base_r + 18 * ridge1, 10, 150)
            g = np.clip(base_g + 26 * ridge1, 16, 210)
            b = np.clip(base_b + 30 * ridge1, 22, 225)
            mark_hi = (210, 238, 246, 150)
            mark_lo = (10, 20, 28, 150)

        rgb_arr = np.stack([r, g, b], axis=-1).astype(np.uint8)
        img = Image.fromarray(rgb_arr, mode="RGB").convert("RGBA")

        # Subtle embossed hexagonal Tanux Aperture mark in lower-right corner
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        cx, cy, rad = w - 270, h - 250, 128
        for i in range(6):
            a0 = math.radians(i * 60 - 90)
            a1 = math.radians((i + 1) * 60 - 90)
            a2 = math.radians((i + 0.6) * 60 - 90)
            p0 = (cx + rad * math.cos(a0), cy + rad * math.sin(a0))
            p1 = (cx + rad * math.cos(a1), cy + rad * math.sin(a1))
            p2 = (cx + rad * 0.56 * math.cos(a2), cy + rad * 0.56 * math.sin(a2))
            p3 = (cx + rad * 0.56 * math.cos(a0), cy + rad * 0.56 * math.sin(a0))
            sh = [(x + 4, y + 6) for x, y in (p0, p1, p2, p3)]
            draw.polygon(sh, fill=mark_lo)
            draw.polygon([p0, p1, p2, p3], outline=mark_hi, width=3)
        overlay = overlay.filter(ImageFilter.GaussianBlur(radius=0.8))
        img = Image.alpha_composite(img, overlay).convert("RGB")
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, quality=92, optimize=True)
        print("wallpaper:", out, flush=True)


# ---------------------------------------------------------------------------
# Standalone KDE Plasma 6 Package (.tar.gz)
# ---------------------------------------------------------------------------


def pack():
    archive = ROOT / "build/ag-kde.tar.gz"
    archive.parent.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive, "w:gz", compresslevel=6) as out:
        for spec in SPECS:
            for rel in (
                f"icons/{spec.id}",
                f"plasma/desktoptheme/{spec.id}",
                f"plasma/look-and-feel/org.tanux.{spec.id}",
            ):
                out.add(
                    ASSETS / rel,
                    arcname=rel,
                    filter=lambda t: None if Path(t.name).name.startswith(".") else t,
                )
            # Add Linux case-sensitive aliases missing on case-insensitive macOS APFS
            names = {m.name for m in out.getmembers()}
            for size in ("16x16", "22x22", "scalable"):
                for suffix in (".svg", "-symbolic.svg"):
                    for alias, master in (
                        ("alacritty", "Alacritty"),
                        ("org.gnome.clocks", "clock"),
                        ("org.gnome.Clocks", "clock"),
                    ):
                        member_name = f"icons/{spec.id}/{size}/apps/{alias}{suffix}"
                        if member_name not in names:
                            info = tarfile.TarInfo(member_name)
                            info.type = tarfile.SYMTYPE
                            info.linkname = master + suffix
                            info.mode = 0o777
                            out.addfile(info)
                            names.add(member_name)
            out.add(
                ASSETS / f"plasma/desktoptheme/{spec.id}/colors",
                arcname=f"color-schemes/{spec.scheme}.colors",
            )
            wp = ASSETS / "wallpapers" / spec.wallpaper
            if wp.is_file():
                out.add(wp, arcname=f"wallpapers/tanux/{spec.wallpaper}")
    print("packed:", archive, flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--wallpapers", action="store_true", help="Regenerate 4K wallpapers")
    cli.add_argument("--pack", action="store_true", help="Write build/ag-kde.tar.gz")
    args = cli.parse_args()

    shared = ip.catalog()
    required = ip.linux_names(shared)

    for spec in SPECS:
        build_icons(spec, shared)
        masters = ip.verify(ASSETS / "icons" / spec.id, required)
        print(
            f"{spec.id:12} {masters:4} masters + {len(shared) - masters:4} aliases ({len(required)} Linux lookups)",
            flush=True,
        )
        build_plasma(spec)

    generate_wallpapers(force=args.wallpapers)
    if args.pack:
        pack()


if __name__ == "__main__":
    main()
