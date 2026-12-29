"""Build and validate the AGY Flow KDE Plasma 6 theme family.

Creates everything from the AGY Flow interactive mockup:
1. Four zero-squircle freeform Linux icon themes:
   - agy-flow        (Glacier Glass — flagship)
   - agy-flow-wire   (Mono Wire — adaptive line + duotone)
   - agy-flow-nordic (Nordic Paper — Scandinavian matte craft)
   - agy-flow-neon   (Prism Neon — smoked core + electric rim)
2. All 7 PuwBar-inspired glass Plasma 6 Desktop Themes (Plasma Styles) + Light Glass:
   - agy-flow (Liquid Glass), agy-flow-frosted, agy-flow-clear, agy-flow-flat,
     agy-flow-reflection, agy-flow-transparent, agy-flow-matte, agy-flow-light
3. Custom Plasma 6 Sonoma-style Desktop Telemetry Plasmoid:
   - org.tanux.agyflow.widgets (2x1 CPU/RAM rings + 1x1 Network bars + 1x1 GPU ring)
4. Global Theme (Look & Feel) org.tanux.agy-flow + standalone macOS-style layout
   (assets/layouts/agy-flow-layout.js) with exact macOS dock icon-to-dock proportions
5. Eight 4K (3840x2160) mockup-inspired wallpapers: dusk, glacier, aurora, slate, nordic, prism, sunrise, abyss
"""

import argparse
import json
import math
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import art  # noqa: E402
import icon_parity as ip  # noqa: E402


@dataclass(frozen=True)
class IconSpec:
    id: str
    title: str
    comment: str
    dark: bool = True


ICON_SPECS = [
    IconSpec(
        id="agy-flow",
        title="AGY Flow",
        comment="Freeform Glacier Glass Linux icons with layered translucent planes and zero squircles",
    ),
    IconSpec(
        id="agy-flow-wire",
        title="AGY Flow Mono",
        comment="Freeform adaptive monoline Linux icons with subtle duotone accents and zero squircles",
    ),
    IconSpec(
        id="agy-flow-nordic",
        title="AGY Flow Nordic",
        comment="Freeform Scandinavian matte paper-cutout Linux icons with warm muted tones",
    ),
    IconSpec(
        id="agy-flow-neon",
        title="AGY Flow Neon",
        comment="Freeform smoked-core Linux icons with luminous electric rim strokes for dark glass",
    ),
]


@dataclass(frozen=True)
class PlasmaStyleSpec:
    id: str
    title: str
    scheme: str
    description: str
    dark: bool
    radius: int
    panel_alpha: float
    translucent_alpha: float
    widget_alpha: float
    popup_alpha: float
    rim_color: str
    rim_alpha: float
    rim_accent: str
    rim_accent_alpha: float
    blur_contrast: float
    blur_saturation: float
    adaptive: bool
    # base view button header fg muted accent link hover
    palette: str


DARK_PALETTE = "0f172a 0b1120 1e293b 141e33 f1f5f9 94a3b8 38bdf8 7dd3fc 24324a"
LIGHT_PALETTE = "eef4fb f8fafc e2eaf4 e6eef8 0f172a 475569 0ea5e9 0284c7 d4e2f2"

PLASMA_STYLES = [
    PlasmaStyleSpec(
        id="agy-flow",
        title="AGY Flow (Liquid Glass)",
        scheme="AGYFlowDark",
        description="Refractive Liquid Glass Plasma 6 style with optical rim highlights and macOS dock proportions",
        dark=True,
        radius=18,
        panel_alpha=0.38,
        translucent_alpha=0.28,
        widget_alpha=0.40,
        popup_alpha=0.74,
        rim_color="#ffffff",
        rim_alpha=0.44,
        rim_accent="#7dd3fc",
        rim_accent_alpha=0.32,
        blur_contrast=0.22,
        blur_saturation=1.45,
        adaptive=True,
        palette=DARK_PALETTE,
    ),
    PlasmaStyleSpec(
        id="agy-flow-frosted",
        title="AGY Flow (Floating Frosted)",
        scheme="AGYFlowDark",
        description="Smooth Floating Frosted glass dock and panels with soft elevation",
        dark=True,
        radius=18,
        panel_alpha=0.56,
        translucent_alpha=0.44,
        widget_alpha=0.54,
        popup_alpha=0.78,
        rim_color="#ffffff",
        rim_alpha=0.20,
        rim_accent="#ffffff",
        rim_accent_alpha=0.0,
        blur_contrast=0.26,
        blur_saturation=1.25,
        adaptive=True,
        palette=DARK_PALETTE,
    ),
    PlasmaStyleSpec(
        id="agy-flow-clear",
        title="AGY Flow (Crystal Clear)",
        scheme="AGYFlowDark",
        description="Ultra-clear optical rim dock keeping the desktop backdrop sharp behind the bar",
        dark=True,
        radius=18,
        panel_alpha=0.14,
        translucent_alpha=0.10,
        widget_alpha=0.18,
        popup_alpha=0.68,
        rim_color="#ffffff",
        rim_alpha=0.46,
        rim_accent="#e0f2fe",
        rim_accent_alpha=0.20,
        blur_contrast=0.08,
        blur_saturation=1.05,
        adaptive=False,
        palette=DARK_PALETTE,
    ),
    PlasmaStyleSpec(
        id="agy-flow-flat",
        title="AGY Flow (Flat Frosted)",
        scheme="AGYFlowDark",
        description="Minimal architectural frosted blur with tighter corners and crisp 1px rim",
        dark=True,
        radius=12,
        panel_alpha=0.68,
        translucent_alpha=0.58,
        widget_alpha=0.66,
        popup_alpha=0.82,
        rim_color="#ffffff",
        rim_alpha=0.14,
        rim_accent="#ffffff",
        rim_accent_alpha=0.0,
        blur_contrast=0.24,
        blur_saturation=1.15,
        adaptive=False,
        palette=DARK_PALETTE,
    ),
    PlasmaStyleSpec(
        id="agy-flow-reflection",
        title="AGY Flow (Reflection)",
        scheme="AGYFlowDark",
        description="Frameless floating dock icons with translucent glass desktop widgets and popups",
        dark=True,
        radius=18,
        panel_alpha=0.01,
        translucent_alpha=0.01,
        widget_alpha=0.34,
        popup_alpha=0.74,
        rim_color="#ffffff",
        rim_alpha=0.0,
        rim_accent="#ffffff",
        rim_accent_alpha=0.0,
        blur_contrast=0.15,
        blur_saturation=1.15,
        adaptive=False,
        palette=DARK_PALETTE,
    ),
    PlasmaStyleSpec(
        id="agy-flow-transparent",
        title="AGY Flow (Fully Transparent)",
        scheme="AGYFlowDark",
        description="Pure frameless transparent bar and dock with minimal glass popups",
        dark=True,
        radius=18,
        panel_alpha=0.001,
        translucent_alpha=0.001,
        widget_alpha=0.24,
        popup_alpha=0.72,
        rim_color="#ffffff",
        rim_alpha=0.0,
        rim_accent="#ffffff",
        rim_accent_alpha=0.0,
        blur_contrast=0.10,
        blur_saturation=1.0,
        adaptive=False,
        palette=DARK_PALETTE,
    ),
    PlasmaStyleSpec(
        id="agy-flow-matte",
        title="AGY Flow (Matte Linux)",
        scheme="AGYFlowDark",
        description="Zero-glass solid matte dark slate dock and panels with rounded pill geometry",
        dark=True,
        radius=15,
        panel_alpha=0.98,
        translucent_alpha=0.96,
        widget_alpha=0.96,
        popup_alpha=0.98,
        rim_color="#ffffff",
        rim_alpha=0.10,
        rim_accent="#ffffff",
        rim_accent_alpha=0.0,
        blur_contrast=0.30,
        blur_saturation=1.0,
        adaptive=False,
        palette="181e29 111620 232b3a 181e29 f1f5f9 94a3b8 38bdf8 7dd3fc 2c3649",
    ),
    PlasmaStyleSpec(
        id="agy-flow-light",
        title="AGY Flow (Light Glass)",
        scheme="AGYFlowLight",
        description="Light Glacier Mist frosted glass dock, menu bar, and widgets",
        dark=False,
        radius=18,
        panel_alpha=0.46,
        translucent_alpha=0.34,
        widget_alpha=0.48,
        popup_alpha=0.80,
        rim_color="#ffffff",
        rim_alpha=0.76,
        rim_accent="#7dd3fc",
        rim_accent_alpha=0.24,
        blur_contrast=0.20,
        blur_saturation=1.35,
        adaptive=True,
        palette=LIGHT_PALETTE,
    ),
]


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        path.unlink()
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return
    path.write_text(text, encoding="utf-8")


def link_rel(path: Path, target: Path):
    dest = os.path.relpath(target, path.parent)
    if path.is_symlink() and os.readlink(path) == dest:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() or path.exists():
        path.unlink()
    path.symlink_to(dest)


def index_theme(spec: IconSpec) -> str:
    ref = (ASSETS / "icons/cx-frost/index.theme").read_text(encoding="utf-8")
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


def adaptive_svg(spec: IconSpec, rel: str) -> str:
    ink = art.THEMES[spec.id]["ink"]
    size, cat, filename = rel.rsplit("/", 2)
    name = filename.removesuffix(".svg").removesuffix("-symbolic")
    pixels = 24 if size == "scalable" else int(size.split("x")[0].split("/")[-1])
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
    src = ip.REF / rel
    if src.is_file() and not src.is_symlink():
        data = src.read_text(encoding="utf-8").replace(ip.MARK + "\n", "")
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


def build_icons(spec: IconSpec, shared: dict[str, str]):
    dest = ASSETS / "icons" / spec.id
    write(dest / "index.theme", index_theme(spec))

    masters = {}
    aliases = {}
    for rel, target in sorted(shared.items()):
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
            and base_name in ("user-home", "user-trash", "user-trash-full", *("folder-" + f for f in ip.FOLDERS))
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
                    resolved_stem = path.resolve().stem.removesuffix("-symbolic").lower()
                    if resolved_stem != app_name.lower():
                        if size == "scalable" and not suffix.startswith("-symbolic"):
                            write(path, art.render_scalable(spec.id, "apps", app_name))
                        else:
                            write(path, adaptive_svg(spec, rel))


# ---------------------------------------------------------------------------
# Plasma 6 Desktop Themes (7 PuwBar Glass Styles + Light Glass)
# ---------------------------------------------------------------------------


def rgb(hexcode: str) -> str:
    return ",".join(str(n) for n in bytes.fromhex(hexcode))


def frame_svg(prefix, color, radius, opacity, y, rim_color=None, rim_alpha=0.0, rim_accent=None, rim_accent_alpha=0.0, indicator=False):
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
        "top": f"M{a} 2.6h24",
        "bottom": f"M{a} {end + r - 0.6}h24",
        "left": f"M2.6 {a}v24",
        "right": f"M{end + r - 0.6} {a}v24",
        "topleft": f"M2.6 {a}a{r - 0.6} {r - 0.6} 0 0 1 {r - 0.6} -{r - 0.6}",
        "topright": f"M{end} 2.6a{r - 0.6} {r - 0.6} 0 0 1 {r - 0.6} {r - 0.6}",
        "bottomleft": f"M2.6 {end}a{r - 0.6} {r - 0.6} 0 0 0 {r - 0.6} {r - 0.6}",
        "bottomright": f"M{end + r - 0.6} {end}a{r - 0.6} {r - 0.6} 0 0 1 -{r - 0.6} {r - 0.6}",
    }
    out = f'<g transform="translate(0 {y})" fill="{color}">\n'
    for name, d in parts.items():
        out += f'<g id="{prefix}{name}"><path d="{d}" opacity="{opacity}"/>'
        if rim_color and rim_alpha > 0 and name in rim_edges:
            stroke_c = rim_accent if (rim_accent and rim_accent_alpha > 0 and name in ("bottom", "bottomleft", "bottomright")) else rim_color
            stroke_a = rim_accent_alpha if stroke_c == rim_accent else rim_alpha
            out += (
                f'<path d="{rim_edges[name]}" fill="none" stroke="{stroke_c}" '
                f'stroke-width="1.2" opacity="{stroke_a}"/>'
            )
        if indicator and name == "bottom":
            # macOS-style subtle 4px glowing dot indicator
            out += f'<circle cx="{a + 12}" cy="{end + r - 2.2}" r="2.1"/>'
        if indicator and name == "left":
            out += f'<circle cx="4.2" cy="{a + 12}" r="2.1"/>'
        out += "</g>\n"
    return out + "</g>\n"


def surface_svg(parts, margins, rim_color=None, rim_alpha=0.0, rim_accent=None, rim_accent_alpha=0.0):
    """Build Plasma 6 9-slice SVG with explicit (top, bottom, left, right) margins."""
    h = 64 * len(parts)
    out = f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="{h}" viewBox="0 0 64 {h}">\n'
    m_top, m_bot, m_left, m_right = margins
    for i, (prefix, col, radius, alpha, dash) in enumerate(parts):
        out += frame_svg(prefix, col, radius, alpha, i * 64, rim_color, rim_alpha, rim_accent, rim_accent_alpha, dash)
        for side, val in (("top", m_top), ("bottom", m_bot), ("left", m_left), ("right", m_right)):
            w, t = (2, val) if side in ("top", "bottom") else (val, 2)
            out += (
                f'<rect id="{prefix}hint-{side}-margin" x="57" y="{i * 64 + 1}" '
                f'width="{w}" height="{t}" opacity="0"/>\n'
            )
    return out + "</svg>\n"


def build_plasma_style(spec: PlasmaStyleSpec):
    style = ASSETS / "plasma/desktoptheme" / spec.id
    plugin = {
        "Name": spec.title,
        "License": "MIT",
        "Version": "1.0.0",
        "Description": spec.description,
    }
    write(
        style / "metadata.json",
        json.dumps({"X-Plasma-API": "5.0", "KPlugin": dict(plugin, Id=spec.id)}, indent=2) + "\n",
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
        "Complementary": "0d1321" if spec.dark else "dce6f2",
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
            "ForegroundNegative": "fb7185" if light_text else "be123c",
            "ForegroundPositive": "34d399" if light_text else "047857",
            "ForegroundNeutral": "fbbf24" if light_text else "b45309",
            "DecorationFocus": link,
            "DecorationHover": link,
        }
        colors += f"\n[Colors:{role}]\n" + "".join(f"{k}={rgb(v)}\n" for k, v in entries.items())
    colors += (
        f"\n[WM]\nactiveBackground={rgb(header)}\nactiveForeground={rgb(fg)}\n"
        f"inactiveBackground={rgb(base)}\ninactiveForeground={rgb(muted)}\n"
    )
    write(style / "colors", colors)

    fallback = "breeze-dark" if spec.dark else "default"
    write(
        style / "plasmarc",
        f"[Settings]\nfallbackTheme={fallback}\n\n"
        f"[ContrastEffect]\nenabled=true\ncontrast={spec.blur_contrast}\nintensity=1.0\nsaturation={spec.blur_saturation}\n\n"
        f"[AdaptiveTransparency]\nenabled={'true' if spec.adaptive else 'false'}\n",
    )

    tint = "#" + header
    # Tight macOS dock margins (4px top, 6px bottom, 7px left/right) -> ~75% icon-to-dock ratio at height=62
    for folder, p_alpha in [
        ("", spec.panel_alpha),
        ("opaque", 0.98 if spec.panel_alpha > 0.05 else spec.panel_alpha),
        ("translucent", spec.translucent_alpha),
    ]:
        widgets = style / folder / "widgets"
        bar_alpha = p_alpha if folder == "opaque" else round(p_alpha * 0.44, 3)
        write(
            widgets / "panel-background.svg",
            surface_svg(
                [
                    ("", tint, spec.radius, bar_alpha, False),
                    ("floating-", tint, spec.radius, p_alpha, False),
                ],
                (4, 6, 7, 7),
                spec.rim_color,
                spec.rim_alpha,
                spec.rim_accent,
                spec.rim_accent_alpha,
            ),
        )
        write(
            widgets / "background.svg",
            surface_svg(
                [("", tint, spec.radius, spec.widget_alpha, False)],
                (10, 10, 10, 10),
                spec.rim_color,
                max(0.16, spec.rim_alpha * 0.85),
                spec.rim_accent,
                spec.rim_accent_alpha * 0.8,
            ),
        )
        write(
            style / folder / "dialogs/background.svg",
            surface_svg(
                [("", tint, min(18, spec.radius), spec.popup_alpha, False)],
                (10, 10, 10, 10),
                spec.rim_color,
                max(0.18, spec.rim_alpha),
                spec.rim_accent,
                spec.rim_accent_alpha,
            ),
        )

    tasks = []
    for prefix in ("", "south-", "north-", "west-", "east-"):
        for state_name, col, alpha in [
            ("normal", link, 0.001),
            ("focus", link, 0.16),
            ("hover", hover, 0.42),
            ("minimized", link, 0.06),
            ("attention", "f472b6", 0.55),
            ("progress", "34d399", 0.35),
        ]:
            tasks.append(
                (
                    prefix + state_name + "-",
                    "#" + col,
                    12,
                    alpha,
                    state_name in ("normal", "minimized", "focus"),
                )
            )
    write(style / "widgets/tasks.svg", surface_svg(tasks, (2, 4, 2, 2)))


# ---------------------------------------------------------------------------
# Custom Plasma 6 macOS-Style Glass Desktop Telemetry Plasmoid
# ---------------------------------------------------------------------------


def build_plasmoid():
    base = ASSETS / "plasma/plasmoids/org.tanux.agyflow.widgets"
    write(
        base / "metadata.json",
        json.dumps(
            {
                "KPackageStructure": "Plasma/Applet",
                "KPlugin": {
                    "Id": "org.tanux.agyflow.widgets",
                    "Name": "AGY Flow Desktop Widgets",
                    "Description": "macOS-style frosted glass CPU/RAM rings, Network bars, and GPU gauge for KDE Plasma 6",
                    "Icon": "utilities-system-monitor",
                    "Category": "System Information",
                    "License": "MIT",
                    "Version": "1.0.0",
                    "Authors": [{"Name": "Tanux"}],
                },
                "X-Plasma-API-Minimum-Version": "6.0",
            },
            indent=2,
        )
        + "\n",
    )

    write(
        base / "contents/config/main.xml",
        """<?xml version="1.0" encoding="UTF-8"?>
<kcfg xmlns="http://www.kde.org/standards/kcfg/1.0"
      xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
      xsi:schemaLocation="http://www.kde.org/standards/kcfg/1.0
      http://www.kde.org/standards/kcfg/1.0/kcfg.xsd">
  <kcfgfile name=""/>
  <group name="General">
    <entry name="showCpuRam" type="Bool"><default>true</default></entry>
    <entry name="showNetwork" type="Bool"><default>true</default></entry>
    <entry name="showGpu" type="Bool"><default>true</default></entry>
  </group>
</kcfg>
""",
    )

    write(
        base / "contents/config/config.qml",
        """import QtQuick
import org.kde.plasma.configuration

ConfigModel {
    ConfigCategory {
        name: i18n("Widgets")
        icon: "utilities-system-monitor"
        source: "configGeneral.qml"
    }
}
""",
    )

    write(
        base / "contents/ui/configGeneral.qml",
        """import QtQuick
import QtQuick.Controls as QQC2
import QtQuick.Layouts
import org.kde.kirigami as Kirigami

Kirigami.FormLayout {
    property alias cfg_showCpuRam: cpuRamBox.checked
    property alias cfg_showNetwork: netBox.checked
    property alias cfg_showGpu: gpuBox.checked

    QQC2.CheckBox {
        id: cpuRamBox
        Kirigami.FormData.label: i18n("Visible Cards:")
        text: i18n("System (CPU & RAM Rings)")
    }
    QQC2.CheckBox {
        id: netBox
        text: i18n("Network Throughput Bars")
    }
    QQC2.CheckBox {
        id: gpuBox
        text: i18n("GPU Load & Temperature")
    }
}
""",
    )

    write(
        base / "contents/ui/main.qml",
        """import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.kde.ksysguard.sensors as Sensors

PlasmoidItem {
    id: root
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground

    Layout.preferredWidth: 244
    Layout.preferredHeight: mainCol.implicitHeight
    implicitWidth: 244
    implicitHeight: mainCol.implicitHeight

    property bool showCpuRam: Plasmoid.configuration.showCpuRam
    property bool showNetwork: Plasmoid.configuration.showNetwork
    property bool showGpu: Plasmoid.configuration.showGpu

    property real cpuPct: Math.max(0, Math.min(100, Number(cpuSensor.value) || 0))
    property real ramPct: Math.max(0, Math.min(100, Number(ramPctSensor.value) || 0))
    property real ramUsedGb: (Number(ramUsedSensor.value) || 0) / (1024 * 1024 * 1024)
    property real netDownMb: (Number(netDownSensor.value) || 0) / (1024 * 1024)
    property real netUpMb: (Number(netUpSensor.value) || 0) / (1024 * 1024)
    property real gpuPct: Math.max(0, Math.min(100, Number(gpuLoadSensor.value) || 0))
    property real gpuTemp: Number(gpuTempSensor.value) || 0
    property var netHistory: [0.25, 0.45, 0.35, 0.72, 0.58, 0.32]

    Sensors.Sensor { id: cpuSensor; sensorId: "cpu/all/usage"; updateRateLimit: 1500 }
    Sensors.Sensor { id: ramPctSensor; sensorId: "memory/physical/usedPercent"; updateRateLimit: 2000 }
    Sensors.Sensor { id: ramUsedSensor; sensorId: "memory/physical/used"; updateRateLimit: 2000 }
    Sensors.Sensor { id: netDownSensor; sensorId: "network/all/download"; updateRateLimit: 1500 }
    Sensors.Sensor { id: netUpSensor; sensorId: "network/all/upload"; updateRateLimit: 1500 }
    Sensors.Sensor { id: gpuLoadSensor; sensorId: "gpu/all/usage"; updateRateLimit: 2000 }
    Sensors.Sensor { id: gpuTempSensor; sensorId: "gpu/gpu0/temperature"; updateRateLimit: 3000 }

    Timer {
        interval: 1500
        running: root.showNetwork
        repeat: true
        onTriggered: {
            var level = Math.max(0.15, Math.min(1.0, (root.netDownMb + root.netUpMb) / 10.0))
            var arr = root.netHistory.slice(1)
            arr.push(level)
            root.netHistory = arr
        }
    }

    component GlassCard: Rectangle {
        radius: 18
        color: Qt.rgba(0.08, 0.12, 0.20, 0.52)
        border.width: 1
        border.color: Qt.rgba(1, 1, 1, 0.24)
    }

    component RingGauge: Canvas {
        property real value: 0
        property color ringColor: "#38bdf8"
        width: 40; height: 40
        onValueChanged: requestPaint()
        onPaint: {
            var ctx = getContext("2d")
            ctx.reset()
            var cx = width / 2, cy = height / 2, r = width / 2 - 4
            ctx.lineWidth = 3.8
            ctx.lineCap = "round"
            ctx.strokeStyle = "rgba(255,255,255,0.14)"
            ctx.beginPath()
            ctx.arc(cx, cy, r, 0, Math.PI * 2)
            ctx.stroke()
            ctx.strokeStyle = ringColor
            ctx.beginPath()
            ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + (Math.PI * 2 * Math.max(0, Math.min(100, value)) / 100))
            ctx.stroke()
        }
    }

    ColumnLayout {
        id: mainCol
        anchors.left: parent.left
        anchors.right: parent.right
        spacing: 10

        // 2x1 System Card: CPU & RAM Circular Rings
        GlassCard {
            visible: root.showCpuRam
            Layout.fillWidth: true
            implicitHeight: 92

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 12
                spacing: 8

                RowLayout {
                    Layout.fillWidth: true
                    Text {
                        text: "SYSTEM"
                        font.pixelSize: 10
                        font.weight: Font.DemiBold
                        color: "#94a3b8"
                    }
                    Item { Layout.fillWidth: true }
                    Text {
                        text: root.cpuPct > 85 ? "High Load" : "Nominal"
                        font.pixelSize: 10
                        font.family: "monospace"
                        color: root.cpuPct > 85 ? "#fbbf24" : "#34d399"
                    }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 12

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        RingGauge { value: root.cpuPct; ringColor: "#34d399" }
                        ColumnLayout {
                            spacing: 0
                            Text { text: Math.round(root.cpuPct) + "%"; font.pixelSize: 13; font.bold: true; font.family: "monospace"; color: "#f8fafc" }
                            Text { text: "CPU"; font.pixelSize: 10; color: "#94a3b8" }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        RingGauge { value: root.ramPct; ringColor: "#38bdf8" }
                        ColumnLayout {
                            spacing: 0
                            Text { text: root.ramUsedGb.toFixed(1) + "G"; font.pixelSize: 13; font.bold: true; font.family: "monospace"; color: "#f8fafc" }
                            Text { text: "RAM"; font.pixelSize: 10; color: "#94a3b8" }
                        }
                    }
                }
            }
        }

        // Bottom 1x1 + 1x1 Row: Network Bars + GPU Ring
        RowLayout {
            visible: root.showNetwork || root.showGpu
            Layout.fillWidth: true
            spacing: 10

            GlassCard {
                visible: root.showNetwork
                Layout.fillWidth: true
                implicitHeight: 92

                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 11
                    spacing: 6

                    RowLayout {
                        Layout.fillWidth: true
                        Text { text: "NET"; font.pixelSize: 10; font.weight: Font.DemiBold; color: "#94a3b8" }
                        Item { Layout.fillWidth: true }
                        Rectangle { width: 6; height: 6; radius: 3; color: "#38bdf8" }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 26
                        spacing: 3
                        Repeater {
                            model: root.netHistory
                            Rectangle {
                                Layout.fillWidth: true
                                Layout.alignment: Qt.AlignBottom
                                Layout.preferredHeight: Math.max(5, 24 * modelData)
                                radius: 2
                                color: index === 5 ? "#a78bfa" : "#38bdf8"
                                opacity: 0.55 + 0.45 * modelData
                            }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        Text { text: "↓" + root.netDownMb.toFixed(1) + "M"; font.pixelSize: 9.5; font.family: "monospace"; color: "#38bdf8" }
                        Item { Layout.fillWidth: true }
                        Text { text: "↑" + root.netUpMb.toFixed(1) + "M"; font.pixelSize: 9.5; font.family: "monospace"; color: "#a78bfa" }
                    }
                }
            }

            GlassCard {
                visible: root.showGpu
                Layout.fillWidth: true
                implicitHeight: 92

                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 11
                    spacing: 6

                    RowLayout {
                        Layout.fillWidth: true
                        Text { text: "GPU"; font.pixelSize: 10; font.weight: Font.DemiBold; color: "#94a3b8" }
                        Item { Layout.fillWidth: true }
                        Text {
                            text: root.gpuTemp > 0 ? Math.round(root.gpuTemp) + "°C" : "Vulkan"
                            font.pixelSize: 9.5
                            font.family: "monospace"
                            color: "#94a3b8"
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 7
                        RingGauge { width: 36; height: 36; value: root.gpuPct; ringColor: "#a78bfa" }
                        ColumnLayout {
                            spacing: 0
                            Text { text: Math.round(root.gpuPct) + "%"; font.pixelSize: 12.5; font.bold: true; font.family: "monospace"; color: "#f8fafc" }
                            Text { text: "Load"; font.pixelSize: 9.5; color: "#94a3b8" }
                        }
                    }
                }
            }
        }
    }
}
""",
    )


# ---------------------------------------------------------------------------
# Global Theme (Look & Feel) + macOS-Style Layout (Exact macOS Dock Proportions)
# ---------------------------------------------------------------------------


def build_layout_js() -> str:
    return """// AGY Flow Plasma 6 Layout — macOS Global Bar + Sonoma Desktop Widgets + Centered macOS-Proportioned Glass Dock
var old = panels();
for (var i = 0; i < old.length; i++) {
  old[i].remove();
}

// 1. macOS-style slim top Global Menu Bar
var bar = new Panel;
bar.location = "top";
bar.height = 28;
bar.floating = false;
bar.hiding = "none";
bar.opacity = "translucent";

var logoMenu = bar.addWidget("org.kde.plasma.kickoff");
logoMenu.currentConfigGroup = ["General"];
logoMenu.writeConfig("icon", "start-here-kde-plasma-symbolic");
logoMenu.writeConfig("useCustomButtonImage", true);
logoMenu.writeConfig("customButtonImage", "start-here-kde-plasma-symbolic");
logoMenu.reloadConfig();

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
clock.writeConfig("customDateFormat", "ddd MMM d  ");
clock.reloadConfig();

// 2. Centered floating bottom Liquid Glass dock (macOS ~75% icon-to-dock height ratio)
var dock = new Panel;
dock.location = "bottom";
dock.height = 62;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.hiding = "dodgewindows";
dock.opacity = "translucent";

var launcher = dock.addWidget("org.kde.plasma.kickoff");
launcher.currentConfigGroup = ["General"];
launcher.writeConfig("icon", "start-here-kde-plasma");
launcher.writeConfig("useCustomButtonImage", true);
launcher.writeConfig("customButtonImage", "start-here-kde-plasma");
launcher.reloadConfig();

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
  "applications:org.kde.dolphin.desktop",
  "applications:org.kde.konsole.desktop",
  "applications:org.mozilla.firefox.desktop",
  "applications:org.kde.kate.desktop",
  "applications:systemsettings.desktop",
  "applications:org.kde.discover.desktop",
  "applications:org.kde.plasma-systemmonitor.desktop",
  "applications:org.kde.elisa.desktop"
]);
tasks.writeConfig("iconSpacing", 0);
tasks.writeConfig("maxStripes", 1);
tasks.writeConfig("groupingStrategy", 1);
tasks.writeConfig("launchersInGroup", true);
tasks.reloadConfig();

// macOS-style vertical divider separating Apps from Downloads & Trash
dock.addWidget("org.kde.plasma.marginsseparator");

var downloads = dock.addWidget("org.kde.plasma.folder");
downloads.currentConfigGroup = ["General"];
downloads.writeConfig("url", "file://$HOME/Downloads");
downloads.writeConfig("icon", "folder-downloads");
downloads.writeConfig("useCustomIcon", true);
downloads.reloadConfig();

dock.addWidget("org.kde.plasma.trash");

// 3. Sonoma-style Glass Desktop Telemetry Widgets + Dusk 4K Wallpaper
if (typeof desktopsForActivity === "function") {
  var desktopsArray = desktopsForActivity(currentActivity());
  for (var j = 0; j < desktopsArray.length; j++) {
    var d = desktopsArray[j];
    d.wallpaperPlugin = "org.kde.image";
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    d.writeConfig("Image", "file:///usr/share/backgrounds/tanux/tanux-agy-flow-dusk.jpg");
    d.writeConfig("FillMode", 2);
    d.reloadConfig();

    // Place Sonoma-style AGY Flow desktop widgets at top-left on primary desktop
    if (j === 0) {
      d.addWidget("org.tanux.agyflow.widgets", 24, 48, 244, 198);
    }
  }
}
"""


def build_look_and_feel():
    pkg_id = "org.tanux.agy-flow"
    laf = ASSETS / "plasma/look-and-feel" / pkg_id
    write(
        laf / "metadata.json",
        json.dumps(
            {
                "KPackageStructure": "Plasma/LookAndFeel",
                "KPlugin": {
                    "Id": pkg_id,
                    "Name": "AGY Flow",
                    "Description": "Liquid Glass macOS-proportioned dock, Sonoma-style desktop telemetry widgets, and freeform Linux icons",
                    "License": "MIT",
                    "Version": "1.0.0",
                },
            },
            indent=2,
        )
        + "\n",
    )
    write(
        laf / "contents/defaults",
        """[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme=AGYFlowDark

[kdeglobals][Icons]
Theme=agy-flow

[plasmarc][Theme]
name=agy-flow

[kwinrc][org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze

[ksplashrc][KSplash]
Engine=KSplashQML
Theme=org.tanux.agy-flow

[Wallpaper]
Image=file:///usr/share/backgrounds/tanux/tanux-agy-flow-dusk.jpg
""",
    )
    layout_js = build_layout_js()
    write(laf / "contents/layouts/org.kde.plasma.desktop-layout.js", layout_js)
    write(ASSETS / "layouts/agy-flow-layout.js", layout_js)

    splash_tpl = (ROOT / "scripts/splash/Splash.qml").read_text(encoding="utf-8")
    qml = (
        splash_tpl.replace("@BACKGROUND@", "#0b1120")
        .replace("@TOP@", "#131c31")
        .replace("@INK@", "#f1f5f9")
    )
    write(laf / "contents/splash/Splash.qml", qml)
    write(
        laf / "contents/splash/images/grid.svg",
        (ASSETS / "icons/agy-flow/scalable/apps/start-here-kde-plasma.svg").read_text(encoding="utf-8"),
    )


# ---------------------------------------------------------------------------
# 4K Wallpapers inspired by the AGY Flow mockup (3840x2160, 8 variants)
# ---------------------------------------------------------------------------

WALLPAPER_SPECS = [
    # (filename, base_top, base_bot, glows[(cx,cy,sx,sy,rgb)], ribbons[(y0,amp,freq,phase,thick,cx,sx,rgb)], beam_rgb)
    (
        "tanux-agy-flow-dusk.jpg",
        (11, 16, 30),
        (19, 30, 48),
        [
            (0.18, 0.22, 0.36, 0.30, (28, 86, 128)),
            (0.82, 0.26, 0.34, 0.30, (74, 52, 134)),
            (0.50, 0.56, 0.44, 0.26, (22, 54, 96)),
        ],
        [
            (0.87, 0.055, 1.35, 0.4, 0.095, 0.34, 0.34, (24, 152, 166)),
            (0.90, 0.048, 1.55, 2.2, 0.085, 0.70, 0.32, (124, 62, 168)),
            (0.94, 0.030, 2.10, 1.1, 0.048, 0.52, 0.38, (56, 189, 248)),
        ],
        (96, 165, 250),
    ),
    (
        "tanux-agy-flow-glacier.jpg",
        (224, 236, 248),
        (206, 224, 242),
        [
            (0.18, 0.20, 0.38, 0.32, (24, 22, 12)),
            (0.84, 0.24, 0.36, 0.30, (22, 12, 24)),
            (0.50, 0.48, 0.42, 0.28, (14, 16, 12)),
        ],
        [
            (0.86, 0.052, 1.30, 0.3, 0.100, 0.32, 0.36, (-52, 14, 24)),
            (0.90, 0.046, 1.55, 2.1, 0.090, 0.72, 0.34, (16, -24, 18)),
            (0.93, 0.026, 2.00, 0.9, 0.042, 0.50, 0.40, (26, 26, 22)),
        ],
        (24, 30, 34),
    ),
    (
        "tanux-agy-flow-aurora.jpg",
        (7, 15, 24),
        (14, 28, 38),
        [
            (0.24, 0.24, 0.38, 0.26, (14, 108, 102)),
            (0.76, 0.20, 0.36, 0.26, (52, 62, 138)),
            (0.52, 0.38, 0.42, 0.22, (18, 86, 94)),
        ],
        [
            (0.82, 0.075, 1.25, 0.1, 0.105, 0.36, 0.38, (22, 178, 142)),
            (0.88, 0.055, 1.70, 2.5, 0.082, 0.68, 0.34, (56, 148, 212)),
            (0.93, 0.032, 2.20, 1.4, 0.046, 0.56, 0.28, (214, 154, 62)),
        ],
        (52, 211, 153),
    ),
    (
        "tanux-agy-flow-slate.jpg",
        (14, 17, 23),
        (24, 29, 38),
        [
            (0.22, 0.22, 0.38, 0.30, (42, 49, 62)),
            (0.80, 0.28, 0.36, 0.30, (34, 42, 56)),
            (0.50, 0.60, 0.46, 0.28, (24, 30, 42)),
        ],
        [
            (0.86, 0.048, 1.20, 0.6, 0.095, 0.36, 0.38, (74, 88, 108)),
            (0.91, 0.042, 1.50, 2.4, 0.080, 0.68, 0.34, (58, 76, 102)),
            (0.94, 0.024, 2.05, 1.2, 0.040, 0.50, 0.42, (132, 152, 178)),
        ],
        (148, 163, 184),
    ),
    (
        "tanux-agy-flow-nordic.jpg",
        (24, 22, 23),
        (36, 33, 34),
        [
            (0.20, 0.24, 0.38, 0.30, (86, 56, 46)),
            (0.80, 0.24, 0.36, 0.30, (54, 74, 68)),
            (0.50, 0.54, 0.44, 0.28, (64, 52, 44)),
        ],
        [
            (0.86, 0.056, 1.25, 0.5, 0.098, 0.34, 0.36, (158, 92, 68)),
            (0.90, 0.046, 1.60, 2.3, 0.086, 0.70, 0.34, (78, 126, 112)),
            (0.94, 0.026, 2.05, 1.0, 0.044, 0.52, 0.36, (194, 156, 98)),
        ],
        (214, 180, 140),
    ),
    (
        "tanux-agy-flow-prism.jpg",
        (8, 9, 18),
        (14, 15, 30),
        [
            (0.18, 0.22, 0.34, 0.28, (18, 86, 134)),
            (0.82, 0.24, 0.34, 0.28, (118, 30, 112)),
            (0.52, 0.50, 0.40, 0.26, (54, 28, 116)),
        ],
        [
            (0.86, 0.060, 1.45, 0.2, 0.088, 0.30, 0.34, (14, 188, 232)),
            (0.90, 0.052, 1.65, 2.1, 0.084, 0.72, 0.32, (214, 48, 154)),
            (0.93, 0.028, 2.25, 1.2, 0.042, 0.50, 0.38, (139, 92, 246)),
        ],
        (125, 211, 252),
    ),
    (
        "tanux-agy-flow-sunrise.jpg",
        (246, 234, 230),
        (232, 224, 242),
        [
            (0.20, 0.20, 0.38, 0.32, (16, 10, -4)),
            (0.82, 0.24, 0.36, 0.30, (-10, 4, 20)),
            (0.50, 0.52, 0.44, 0.28, (12, 8, 6)),
        ],
        [
            (0.86, 0.054, 1.30, 0.4, 0.102, 0.32, 0.36, (18, -32, -36)),
            (0.90, 0.048, 1.55, 2.2, 0.090, 0.70, 0.34, (-18, -26, 22)),
            (0.94, 0.028, 2.00, 1.1, 0.044, 0.52, 0.38, (24, 14, -10)),
        ],
        (28, 22, 18),
    ),
    (
        "tanux-agy-flow-abyss.jpg",
        (5, 12, 26),
        (10, 22, 44),
        [
            (0.22, 0.26, 0.38, 0.30, (12, 68, 118)),
            (0.80, 0.24, 0.36, 0.30, (18, 46, 124)),
            (0.48, 0.58, 0.44, 0.28, (10, 56, 98)),
        ],
        [
            (0.85, 0.062, 1.30, 0.3, 0.096, 0.34, 0.36, (16, 168, 198)),
            (0.90, 0.050, 1.60, 2.4, 0.086, 0.70, 0.34, (36, 98, 214)),
            (0.94, 0.026, 2.15, 1.0, 0.042, 0.48, 0.36, (94, 234, 212)),
        ],
        (56, 189, 248),
    ),
]


def render_wallpaper(spec, nx, ny, dither):
    import numpy as np

    _, base_top, base_bot, glows, ribbons, beam_rgb = spec
    r = base_top[0] + (base_bot[0] - base_top[0]) * ny
    g = base_top[1] + (base_bot[1] - base_top[1]) * ny
    b = base_top[2] + (base_bot[2] - base_top[2]) * ny

    # Soft upper/mid atmospheric radial glows
    for cx, cy, sx, sy, col in glows:
        wgt = np.exp(-(((nx - cx) / sx) ** 2 + ((ny - cy) / sy) ** 2))
        r = r + col[0] * wgt
        g = g + col[1] * wgt
        b = b + col[2] * wgt

    # Subtle diagonal optical glass mist beam
    diag = np.exp(-(((ny - (0.72 - 0.46 * nx)) / 0.26) ** 2)) * 0.14
    r = r + beam_rgb[0] * diag
    g = g + beam_rgb[1] * diag
    b = b + beam_rgb[2] * diag

    # Sweeping curved bottom optical-refraction silk ribbons (visible through Liquid Glass dock)
    is_light = (base_top[0] + base_top[1] + base_top[2]) > 400
    gain = 1.0 if is_light else 0.72
    for y0, amp, freq, phase, thick, cx, sx, col in ribbons:
        curve = y0 + amp * np.sin(nx * math.pi * freq + phase)
        env = np.exp(-(((nx - cx) / sx) ** 2))
        band = np.exp(-(((ny - curve) / thick) ** 2)) * env
        # Subtle crisp highlight ridge along the upper crest of each ribbon
        ridge = np.exp(-(((ny - (curve - thick * 0.34)) / (thick * 0.24)) ** 2)) * env * 0.16
        total = (band + ridge) * gain
        r = r + col[0] * total
        g = g + col[1] * total
        b = b + col[2] * total

    # Soft highlight roll-off on dark wallpapers so overlapping ribbons stay saturated instead of clipping white
    if not is_light:
        r = 255.0 * (1.0 - np.exp(-np.maximum(r, 0.0) / 215.0))
        g = 255.0 * (1.0 - np.exp(-np.maximum(g, 0.0) / 215.0))
        b = 255.0 * (1.0 - np.exp(-np.maximum(b, 0.0) / 215.0))

    # Triangular dithering to eliminate 8-bit gradient banding on 4K displays
    rgb_arr = np.stack(
        [
            np.clip(r + dither, 0, 255),
            np.clip(g + dither, 0, 255),
            np.clip(b + dither, 0, 255),
        ],
        axis=-1,
    ).astype(np.uint8)
    return rgb_arr


def generate_wallpapers(force=False):
    import numpy as np
    from PIL import Image

    targets = [s for s in WALLPAPER_SPECS if force or not (ASSETS / "wallpapers" / s[0]).exists()]
    if not targets:
        return

    w, h = 3840, 2160
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = xx / w
    ny = yy / h
    rng = np.random.default_rng(42)
    dither = (rng.random((h, w), dtype=np.float32) + rng.random((h, w), dtype=np.float32) - 1.0) * 0.65

    for spec in targets:
        out = ASSETS / "wallpapers" / spec[0]
        rgb_arr = render_wallpaper(spec, nx, ny, dither)
        out.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(rgb_arr, mode="RGB").save(out, quality=93, optimize=True)
        print(f"wallpaper:         {out.name} ({out.stat().st_size // 1024} KB)", flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--wallpapers", action="store_true", help="Regenerate all 8 4K wallpapers")
    cli.add_argument("--wallpapers-only", action="store_true", help="Only regenerate all 8 4K wallpapers")
    cli.add_argument("--plasma-only", action="store_true", help="Only rebuild Plasma styles, plasmoid, and layout")
    args = cli.parse_args()

    if args.wallpapers_only:
        generate_wallpapers(force=True)
        return

    if args.plasma_only:
        for pspec in PLASMA_STYLES:
            build_plasma_style(pspec)
            print(f"plasma style:      {pspec.id}", flush=True)
        build_plasmoid()
        build_look_and_feel()
        print("updated plasma styles + layout with transparent top bar", flush=True)
        return

    shared = ip.catalog()
    required = ip.linux_names(shared)

    for spec in ICON_SPECS:
        build_icons(spec, shared)
        masters = ip.verify(ASSETS / "icons" / spec.id, required)
        print(
            f"{spec.id:18} {masters:4} masters + {len(shared) - masters:4} aliases ({len(required)} Linux lookups)",
            flush=True,
        )

    for pspec in PLASMA_STYLES:
        build_plasma_style(pspec)
        print(f"plasma style:      {pspec.id}", flush=True)

    build_plasmoid()
    print("plasmoid:          org.tanux.agyflow.widgets", flush=True)

    build_look_and_feel()
    print("look-and-feel:     org.tanux.agy-flow + assets/layouts/agy-flow-layout.js", flush=True)

    generate_wallpapers(force=args.wallpapers)


if __name__ == "__main__":
    main()
