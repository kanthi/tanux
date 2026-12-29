"""High-craft tactile monochrome & optical glass vector artwork for the AG KDE icon family.

All scalable icons render on a crisp 256x256 grid with true ~21% rounded-square
geometry (rx=48 on a 224x224 tile), multi-stop brushed-metal gradients, soft
cast shadows, specular rim bevels, and rich surface micro-textures across:
- ag-dark:  Obsidian, pebbled leather, fluted aluminum, brushed gunmetal
- ag-light: Warm alabaster leather, bead-blasted silver, satin titanium
- ag-glass: Beveled transparent optical glass, frosted panes, fluted crystal
"""

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import icon_parity as ip  # noqa: E402


PALETTES = {
    "ag-dark": {
        "bg_top": "#2b2e35",
        "bg_mid": "#1a1c21",
        "bg_bot": "#0e0f12",
        "rim_top": "#8d94a0",
        "rim_mid": "#3f434c",
        "rim_bot": "#090a0c",
        "bevel_in": "#5c626e",
        "shadow": "#000000",
        "shadow_op": "0.62",
        "m0": "#b8bfc9",
        "m1": "#7e8591",
        "m2": "#464b54",
        "m3": "#6c727e",
        "m4": "#25282e",
        "m_edge": "#0d0e11",
        "plate_hi": "#343840",
        "plate_lo": "#15171b",
        "leather_hi": "#26282e",
        "leather_lo": "#121317",
        "stitch": "#5b606b",
        "screen_top": "#1c1f25",
        "screen_bot": "#08090b",
        "screen_ink": "#d6dce6",
        "glyph_hi": "#cfd5df",
        "glyph_mid": "#888f9b",
        "glyph_lo": "#444952",
        "glyph_shadow": "#050608",
        "rib_hi": "#484d57",
        "rib_lo": "#0f1014",
        "paper_top": "#31353d",
        "paper_bot": "#1b1d23",
        "ink": "#eef1f6",
        "glass": False,
        "dark": True,
    },
    "ag-light": {
        "bg_top": "#fafbfc",
        "bg_mid": "#e8eaef",
        "bg_bot": "#cdd2da",
        "rim_top": "#ffffff",
        "rim_mid": "#d0d5de",
        "rim_bot": "#8d94a1",
        "bevel_in": "#ffffff",
        "shadow": "#1d222b",
        "shadow_op": "0.26",
        "m0": "#ffffff",
        "m1": "#dfe3ea",
        "m2": "#a6acb8",
        "m3": "#cfd4dd",
        "m4": "#7c8390",
        "m_edge": "#686f7c",
        "plate_hi": "#f4f6f9",
        "plate_lo": "#cfd4dd",
        "leather_hi": "#f3f1eb",
        "leather_lo": "#dedad0",
        "stitch": "#aca79c",
        "screen_top": "#373c46",
        "screen_bot": "#181b20",
        "screen_ink": "#f2f5fa",
        "glyph_hi": "#787f8c",
        "glyph_mid": "#4e545f",
        "glyph_lo": "#2d3138",
        "glyph_shadow": "#ffffff",
        "rib_hi": "#ffffff",
        "rib_lo": "#b0b6c2",
        "paper_top": "#ffffff",
        "paper_bot": "#e3e6ed",
        "ink": "#2d3138",
        "glass": False,
        "dark": False,
    },
    "ag-glass": {
        "bg_top": "#ffffff",
        "bg_mid": "#cfe0ee",
        "bg_bot": "#728ca3",
        "rim_top": "#ffffff",
        "rim_mid": "#d4e6f5",
        "rim_bot": "#92adc4",
        "bevel_in": "#ffffff",
        "shadow": "#060e16",
        "shadow_op": "0.38",
        "m0": "#ffffff",
        "m1": "#e2eef8",
        "m2": "#9eb6cb",
        "m3": "#d0e2f0",
        "m4": "#738da4",
        "m_edge": "#ffffff",
        "plate_hi": "#edf5fc",
        "plate_lo": "#869fb6",
        "leather_hi": "#e4eff8",
        "leather_lo": "#849db3",
        "stitch": "#ffffff",
        "screen_top": "#1b2b3b",
        "screen_bot": "#0a131c",
        "screen_ink": "#f4f9ff",
        "glyph_hi": "#ffffff",
        "glyph_mid": "#e4effa",
        "glyph_lo": "#a8bfd4",
        "glyph_shadow": "#06101a",
        "rib_hi": "#ffffff",
        "rib_lo": "#647d94",
        "paper_top": "#f4f9ff",
        "paper_bot": "#b6cadb",
        "ink": "#f2f6fa",
        "glass": True,
        "dark": True,
    },
}

# True ~21.4% corner-radius rounded square (matching the mockups exactly)
TILE_RECT = 'x="16" y="16" width="224" height="224" rx="48" ry="48"'
INNER_RECT = 'x="22" y="22" width="212" height="212" rx="43" ry="43"'
FRAME_RECT = 'x="28" y="28" width="200" height="200" rx="38" ry="38"'


def base_defs(p):
    g = p["glass"]
    ta = ("0.36", "0.18", "0.28") if g else ("1", "1", "1")
    ma = ("0.92", "0.62", "0.42", "0.70", "0.36") if g else ("1", "1", "1", "1", "1")
    la = ("0.26", "0.16") if g else ("1", "1")
    return f"""<defs>
  <clipPath id="sq"><rect {TILE_RECT}/></clipPath>
  <clipPath id="sqin"><rect {INNER_RECT}/></clipPath>
  <filter id="ds" x="-16%" y="-16%" width="132%" height="136%">
    <feDropShadow dx="0" dy="5" stdDeviation="4.5" flood-color="{p['shadow']}" flood-opacity="{'0.42' if g else ('0.62' if p['dark'] else '0.28')}"/>
  </filter>
  <filter id="ds2" x="-14%" y="-14%" width="128%" height="132%">
    <feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="{p['shadow']}" flood-opacity="{'0.38' if g else ('0.58' if p['dark'] else '0.24')}"/>
  </filter>
  <linearGradient id="tile" x1="0" y1="0" x2="0.15" y2="1">
    <stop offset="0%" stop-color="{p['bg_top']}" stop-opacity="{ta[0]}"/>
    <stop offset="48%" stop-color="{p['bg_mid']}" stop-opacity="{ta[1]}"/>
    <stop offset="100%" stop-color="{p['bg_bot']}" stop-opacity="{ta[2]}"/>
  </linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['rim_top']}" stop-opacity="{'0.95' if g else '0.96'}"/>
    <stop offset="30%" stop-color="{p['rim_mid']}" stop-opacity="{'0.42' if g else '0.55'}"/>
    <stop offset="100%" stop-color="{p['rim_bot']}" stop-opacity="{'0.58' if g else '0.95'}"/>
  </linearGradient>
  <linearGradient id="metal" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{p['m0']}" stop-opacity="{ma[0]}"/>
    <stop offset="26%" stop-color="{p['m1']}" stop-opacity="{ma[1]}"/>
    <stop offset="52%" stop-color="{p['m2']}" stop-opacity="{ma[2]}"/>
    <stop offset="76%" stop-color="{p['m3']}" stop-opacity="{ma[3]}"/>
    <stop offset="100%" stop-color="{p['m4']}" stop-opacity="{ma[4]}"/>
  </linearGradient>
  <linearGradient id="metalv" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['m0']}" stop-opacity="{ma[0]}"/>
    <stop offset="30%" stop-color="{p['m1']}" stop-opacity="{ma[1]}"/>
    <stop offset="68%" stop-color="{p['m2']}" stop-opacity="{ma[2]}"/>
    <stop offset="100%" stop-color="{p['m4']}" stop-opacity="{ma[4]}"/>
  </linearGradient>
  <linearGradient id="metalh" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{p['m4']}" stop-opacity="{ma[4]}"/>
    <stop offset="24%" stop-color="{p['m1']}" stop-opacity="{ma[1]}"/>
    <stop offset="50%" stop-color="{p['m0']}" stop-opacity="{ma[0]}"/>
    <stop offset="78%" stop-color="{p['m2']}" stop-opacity="{ma[2]}"/>
    <stop offset="100%" stop-color="{p['m4']}" stop-opacity="{ma[4]}"/>
  </linearGradient>
  <linearGradient id="plate" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['plate_hi']}" stop-opacity="{'0.34' if g else '1'}"/>
    <stop offset="100%" stop-color="{p['plate_lo']}" stop-opacity="{'0.18' if g else '1'}"/>
  </linearGradient>
  <linearGradient id="leather" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['leather_hi']}" stop-opacity="{la[0]}"/>
    <stop offset="100%" stop-color="{p['leather_lo']}" stop-opacity="{la[1]}"/>
  </linearGradient>
  <linearGradient id="screen" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['screen_top']}" stop-opacity="{'0.76' if g else '1'}"/>
    <stop offset="100%" stop-color="{p['screen_bot']}" stop-opacity="{'0.88' if g else '1'}"/>
  </linearGradient>
  <linearGradient id="glyph" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['glyph_hi']}" stop-opacity="{'0.98' if g else '1'}"/>
    <stop offset="52%" stop-color="{p['glyph_mid']}" stop-opacity="{'0.88' if g else '1'}"/>
    <stop offset="100%" stop-color="{p['glyph_lo']}" stop-opacity="{'0.74' if g else '1'}"/>
  </linearGradient>
  <linearGradient id="paper" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['paper_top']}" stop-opacity="{'0.46' if g else '1'}"/>
    <stop offset="100%" stop-color="{p['paper_bot']}" stop-opacity="{'0.22' if g else '1'}"/>
  </linearGradient>
  <linearGradient id="sheen" x1="0" y1="0" x2="0.65" y2="1">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="{'0.54' if g else '0.18'}"/>
    <stop offset="42%" stop-color="#ffffff" stop-opacity="{'0.12' if g else '0.03'}"/>
    <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="brushed" cx="50%" cy="44%" r="58%">
    <stop offset="0%" stop-color="{p['m0']}" stop-opacity="{'0.34' if g else ('0.42' if p['dark'] else '0.85')}"/>
    <stop offset="48%" stop-color="{p['m2']}" stop-opacity="{'0.16' if g else '0.35'}"/>
    <stop offset="100%" stop-color="{p['bg_bot']}" stop-opacity="{'0.28' if g else '0.72'}"/>
  </radialGradient>
  <pattern id="pebble" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="3" cy="4" r="1.3" fill="#ffffff" opacity="{'0' if g else ('0.05' if p['dark'] else '0.45')}"/>
    <circle cx="11" cy="2" r="1.7" fill="#000000" opacity="{'0' if g else ('0.18' if p['dark'] else '0.05')}"/>
    <circle cx="19" cy="5" r="1.2" fill="#ffffff" opacity="{'0' if g else ('0.04' if p['dark'] else '0.38')}"/>
    <circle cx="6" cy="11" r="1.8" fill="#000000" opacity="{'0' if g else ('0.16' if p['dark'] else '0.04')}"/>
    <circle cx="15" cy="10" r="1.4" fill="#ffffff" opacity="{'0' if g else ('0.05' if p['dark'] else '0.42')}"/>
    <circle cx="22" cy="13" r="1.6" fill="#000000" opacity="{'0' if g else ('0.17' if p['dark'] else '0.05')}"/>
    <circle cx="2" cy="18" r="1.5" fill="#000000" opacity="{'0' if g else ('0.15' if p['dark'] else '0.04')}"/>
    <circle cx="10" cy="17" r="1.2" fill="#ffffff" opacity="{'0' if g else ('0.04' if p['dark'] else '0.40')}"/>
    <circle cx="18" cy="19" r="1.8" fill="#000000" opacity="{'0' if g else ('0.18' if p['dark'] else '0.05')}"/>
    <circle cx="13" cy="22" r="1.3" fill="#ffffff" opacity="{'0' if g else ('0.05' if p['dark'] else '0.35')}"/>
  </pattern>
  <pattern id="flute" width="8" height="256" patternUnits="userSpaceOnUse">
    <rect x="0" y="0" width="3" height="256" fill="{p['rib_hi']}" opacity="{'0.28' if g else ('0.42' if p['dark'] else '0.68')}"/>
    <rect x="3" y="0" width="5" height="256" fill="{p['rib_lo']}" opacity="{'0.24' if g else ('0.52' if p['dark'] else '0.34')}"/>
  </pattern>
  <pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse">
    <path d="M0 10L10 0M-2 2L2 -2M8 12L12 8" stroke="#ffffff" stroke-width="1" opacity="{'0.20' if g else ('0.11' if p['dark'] else '0.55')}"/>
    <path d="M0 0L10 10M8 -2L12 2M-2 8L2 12" stroke="#000000" stroke-width="1" opacity="{'0.20' if g else ('0.30' if p['dark'] else '0.12')}"/>
  </pattern>
</defs>"""


def tile_shell(p, texture="smooth", inset_frame=True):
    """Crisp rounded-square tile with drop shadow, micro-texture, and machined bevel rim."""
    g = p["glass"]
    out = (
        f'<rect {TILE_RECT} transform="translate(0 7)" fill="{p["shadow"]}" opacity="{p["shadow_op"]}"/>'
        f'<rect {TILE_RECT} fill="url(#tile)"/>'
    )
    if texture == "pebble":
        out += f'<rect {TILE_RECT} fill="url(#leather)"/><rect {TILE_RECT} fill="url(#pebble)"/>'
    elif texture == "flute":
        out += f'<g clip-path="url(#sqin)"><rect x="18" y="18" width="220" height="220" fill="url(#flute)"/></g>'
    elif texture == "hatch":
        out += f'<g clip-path="url(#sqin)"><rect x="18" y="18" width="220" height="220" fill="url(#hatch)"/></g>'
    elif texture == "brushed":
        out += f'<rect {TILE_RECT} fill="url(#brushed)"/>'
    if inset_frame:
        out += (
            f'<rect {INNER_RECT} fill="none" stroke="{p["m_edge"]}" stroke-width="2" opacity="{"0.28" if g else "0.55"}"/>'
            f'<rect {FRAME_RECT} fill="none" stroke="{p["bevel_in"]}" stroke-width="1.2" opacity="{"0.32" if g else ("0.18" if p["dark"] else "0.72")}"/>'
        )
    if g:
        out += (
            f'<rect {TILE_RECT} fill="url(#sheen)"/>'
            f'<path d="M22 44Q128 12 234 44Q160 88 22 114Z" clip-path="url(#sq)" fill="url(#sheen)"/>'
        )
    else:
        out += (
            f'<path d="M56 19H200" fill="none" stroke="#ffffff" stroke-width="2.4" '
            f'opacity="{"0.28" if p["dark"] else "0.92"}"/>'
        )
    out += f'<rect {TILE_RECT} fill="none" stroke="url(#rim)" stroke-width="2.8"/>'
    return out


def screw(cx, cy, r, p):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r + 1.2:.1f}" fill="{p["shadow"]}" opacity="0.4"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.1"/>'
        f'<path d="M{cx - r * 0.55:.1f} {cy - r * 0.35:.1f}L{cx + r * 0.55:.1f} {cy + r * 0.35:.1f}" '
        f'stroke="{p["shadow"]}" stroke-width="1.3" opacity="0.65"/>'
    )


def document(title, body, p, size=256):
    # Render at 256x256 native dimensions so KDE/Qt rasterizes crisp bevels & textures.
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 256 256" stroke-linecap="round" stroke-linejoin="round">\n'
        f"<title>{title}</title>\n{base_defs(p)}\n{body}\n</svg>\n"
    )


def embossed_glyph(raw_glyph, p, cx=128, cy=128, box=118, color=None):
    s = box / 24.0
    x = cx - box / 2.0
    y = cy - box / 2.0
    fill = color or "url(#glyph)"
    sh = raw_glyph.replace("currentColor", p["glyph_shadow"])
    fg = raw_glyph.replace("currentColor", fill)
    dy = 3.6 if p["dark"] else 2.6
    sh_op = "0.52" if p["dark"] else "0.75"
    return (
        f'<g transform="translate({x:.2f} {y + dy:.2f}) scale({s:.4f})" opacity="{sh_op}">{sh}</g>'
        f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.4f})">{fg}</g>'
    )


# ---------------------------------------------------------------------------
# Hero Icon Masters (faithful to the ag-dark / ag-light / ag-glass mockups)
# ---------------------------------------------------------------------------


def art_tanux(p):
    """Precision-milled 6-blade hexagonal Tanux Aperture on pebbled leather / crystal."""
    o = tile_shell(p, "pebble", inset_frame=True)
    # Recessed dark well behind the aperture ring
    o += (
        f'<polygon points="128,84 166,106 166,150 128,172 90,150 90,106" '
        f'fill="url(#plate)" stroke="{p["m_edge"]}" stroke-width="1.6" opacity="0.85"/>'
    )
    blade = "M128 46L190 82L162 100L114 72Z"
    blades = ""
    for i in range(6):
        grad_ref = "metal" if i % 2 == 0 else "metalv"
        blades += (
            f'<g transform="rotate({i * 60} 128 128)">'
            f'<path d="{blade}" fill="url(#{grad_ref})" stroke="{p["m_edge"]}" stroke-width="1.8" filter="url(#ds2)"/>'
            f'<path d="M128 49L186 83" stroke="#ffffff" stroke-width="1.8" opacity="{"0.68" if p["glass"] else ("0.48" if p["dark"] else "0.90")}"/>'
            f"</g>"
        )
    o += blades
    # Flush corner rivets on the 6 hexagonal points
    for i in range(6):
        ang = math.radians(i * 60 - 90)
        o += screw(128 + 68 * math.cos(ang), 128 + 68 * math.sin(ang), 3.4, p)
    return o


def art_terminal(p, prompt=">_"):
    """Micro-fluted rounded-square bezel with 4 inset corner screws & recessed glass screen."""
    o = tile_shell(p, "flute", inset_frame=True)
    # Corner screws neatly inside the rounded-square corner zone
    for cx, cy in [(44, 44), (212, 44), (44, 212), (212, 212)]:
        o += screw(cx, cy, 4.4, p)
    # Stepped machined inner bezel + deep recessed glass screen
    o += (
        f'<rect x="52" y="52" width="152" height="152" rx="26" fill="url(#metal)" '
        f'stroke="{p["m_edge"]}" stroke-width="2.2" filter="url(#ds2)"/>'
        f'<rect x="61" y="61" width="134" height="134" rx="19" fill="url(#screen)" '
        f'stroke="{p["rim_top"]}" stroke-width="1.4" opacity="0.98"/>'
        f'<path d="M67 67H189V100Q128 124 67 104Z" fill="url(#sheen)" opacity="0.72"/>'
    )
    ink = p["screen_ink"]
    if prompt == ">_":
        o += (
            f'<g filter="url(#ds2)">'
            f'<path d="M88 98L124 126L88 154" fill="none" stroke="{ink}" stroke-width="13"/>'
            f'<path d="M134 154H170" fill="none" stroke="{ink}" stroke-width="13"/>'
            f"</g>"
        )
    elif prompt == "A":
        o += (
            f'<path d="M128 84L162 164H145L128 122L111 164H94Z" fill="{ink}" filter="url(#ds2)"/>'
            f'<path d="M128 134L139 160L128 174L117 160Z" fill="{ink}" opacity="0.65"/>'
        )
    else:
        o += (
            f'<path d="M82 104L108 126L82 148M118 104L144 126L118 148M152 148H176" '
            f'fill="none" stroke="{ink}" stroke-width="11" filter="url(#ds2)"/>'
        )
    return o


def involute_gear_path(cx, cy, r_tip, r_root, teeth):
    """Build a flat-topped precision-machined mechanical gear path (not spiky triangles)."""
    pts = []
    step = 2 * math.pi / teeth
    for i in range(teeth):
        a0 = i * step
        a1 = a0 + step * 0.14
        a2 = a0 + step * 0.36
        a3 = a0 + step * 0.50
        a4 = a0 + step * 0.64
        a5 = a0 + step * 0.86
        for ang, r in (
            (a0, r_root),
            (a1, r_tip),
            (a2, r_tip),
            (a3, r_root),
            (a4, r_root),
            (a5, r_root),
        ):
            pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return "M" + "L".join(pts) + "Z"


def art_settings(p):
    """Interlocking flat-topped machined gears with spokes & hex hub over cross-hatched steel."""
    o = tile_shell(p, "hatch", inset_frame=True)
    for cx, cy in [(42, 42), (42, 214)]:
        o += screw(cx, cy, 4.0, p)

    def gear(cx, cy, r_tip, r_root, teeth, hole, spokes=0):
        d = involute_gear_path(cx, cy, r_tip, r_root, teeth)
        res = (
            f'<path d="{d}" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.8" filter="url(#ds)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r_root - 6:.1f}" fill="url(#plate)" stroke="{p["rim_top"]}" stroke-width="1.6"/>'
        )
        if spokes:
            for k in range(spokes):
                ang = k * 2 * math.pi / spokes
                hx = cx + (r_root * 0.56) * math.cos(ang)
                hy = cy + (r_root * 0.56) * math.sin(ang)
                res += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{r_root * 0.17:.1f}" fill="url(#tile)" stroke="{p["m_edge"]}" stroke-width="1.4"/>'
        res += (
            f'<circle cx="{cx}" cy="{cy}" r="{hole + 7}" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{hole}" fill="url(#tile)" stroke="{p["rim_top"]}" stroke-width="1.4"/>'
        )
        return res

    o += gear(178, 76, 36, 28, 10, 8)
    o += gear(184, 184, 30, 23, 9, 7)
    o += gear(110, 134, 66, 54, 14, 15, spokes=5)
    return o


def art_files_folder_hero(p):
    """Stitched leather & brushed aluminum layered folder with clasp tab (matching Files close-up)."""
    o = tile_shell(p, "smooth", inset_frame=False)
    # Back aluminum folder tab & ribbed insert
    back = "M36 68Q36 52 52 52H106Q118 52 126 66H204Q220 66 220 82V198Q220 218 200 218H56Q36 218 36 198Z"
    o += f'<path d="{back}" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
    for x in range(52, 104, 6):
        o += f'<line x1="{x}" y1="60" x2="{x}" y2="74" stroke="{p["m_edge"]}" stroke-width="2" opacity="0.45"/>'
    # Crisp inner sheet peeking out
    o += f'<rect x="44" y="80" width="168" height="44" rx="10" fill="url(#paper)" stroke="{p["rim_top"]}" stroke-width="1.4"/>'
    # Stitched pebbled-leather pocket front with curved notch
    pocket = (
        "M24 120Q24 106 38 106H118Q134 106 146 92Q154 84 170 84H218Q232 84 232 98"
        "V194Q232 232 194 232H62Q24 232 24 194Z"
    )
    stitch = (
        "M32 122Q32 114 40 114H120Q138 114 150 100Q158 92 172 92H216Q224 92 224 100"
        "V192Q224 224 192 224H64Q32 224 32 192Z"
    )
    o += f'<path d="{pocket}" fill="url(#leather)" stroke="url(#rim)" stroke-width="2.2" filter="url(#ds)"/>'
    if not p["glass"]:
        o += f'<path d="{pocket}" fill="url(#pebble)"/>'
    else:
        o += f'<path d="{pocket}" fill="url(#sheen)"/>'
    o += f'<path d="{stitch}" fill="none" stroke="{p["stitch"]}" stroke-width="1.8" stroke-dasharray="5 5" opacity="0.72"/>'
    # Machined metallic clasp strap + rivet
    o += (
        f'<rect x="176" y="76" width="24" height="46" rx="10" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.8" filter="url(#ds2)"/>'
        f'<circle cx="188" cy="108" r="6" fill="url(#metalh)" stroke="{p["m_edge"]}" stroke-width="1.4"/>'
    )
    return o


def art_folder(p, badge_glyph=""):
    """Stitched riveted Dolphin Places folder (matching the Dolphin desktop mockups)."""
    g = p["glass"]
    back = "M22 68Q22 44 46 44H98Q112 44 122 60H210Q234 60 234 84V192Q234 218 208 218H48Q22 218 22 192Z"
    front = "M18 98Q18 78 38 78H218Q238 78 238 98V194Q238 222 210 222H46Q18 222 18 194Z"
    stitch = "M28 100Q28 88 40 88H216Q228 88 228 100V192Q228 212 208 212H48Q28 212 28 192Z"
    o = (
        f'<path d="{front}" transform="translate(0 7)" fill="{p["shadow"]}" opacity="{p["shadow_op"]}"/>'
        f'<path d="{back}" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2"/>'
        f'<rect x="34" y="66" width="188" height="22" rx="7" fill="url(#paper)" stroke="{p["rim_top"]}" stroke-width="1.2"/>'
        f'<path d="{front}" fill="url(#leather)" stroke="url(#rim)" stroke-width="2.4" filter="url(#ds2)"/>'
    )
    if not g:
        o += f'<path d="{front}" fill="url(#pebble)"/>'
    else:
        o += f'<path d="{front}" fill="url(#sheen)"/>'
    o += (
        f'<path d="{stitch}" fill="none" stroke="{p["stitch"]}" stroke-width="1.8" '
        f'stroke-dasharray="5 5" opacity="{"0.55" if g else "0.75"}"/>'
    )
    for cx, cy in [(38, 100), (218, 100), (38, 200), (218, 200)]:
        o += screw(cx, cy, 3.6, p)
    if badge_glyph:
        o += embossed_glyph(badge_glyph, p, 128, 152, 84)
    return o


def art_browser(p, variant="globe"):
    o = tile_shell(p, "smooth")
    if variant == "firefox":
        o += (
            f'<circle cx="128" cy="128" r="74" fill="url(#plate)" stroke="url(#rim)" stroke-width="2.5" filter="url(#ds2)"/>'
            f'<path d="M168 62C206 86 210 144 176 180C140 216 78 210 56 164C42 134 52 94 78 72'
            f'C68 104 82 136 112 146C136 154 162 140 166 116C170 96 156 76 138 70Z" '
            f'fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
            f'<circle cx="122" cy="116" r="22" fill="url(#tile)" stroke="{p["rim_top"]}" stroke-width="2"/>'
        )
        return o
    if variant == "chrome":
        o += (
            f'<circle cx="128" cy="128" r="74" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2.2" filter="url(#ds)"/>'
            f'<path d="M128 94H198M99 144L63 84M157 144L122 200" stroke="{p["m_edge"]}" stroke-width="8"/>'
            f'<path d="M128 94H198M99 144L63 84M157 144L122 200" stroke="{p["rim_top"]}" stroke-width="2"/>'
            f'<circle cx="128" cy="128" r="32" fill="url(#plate)" stroke="{p["rim_top"]}" stroke-width="2.6"/>'
            f'<circle cx="128" cy="128" r="20" fill="url(#glyph)"/>'
        )
        return o
    if variant == "chromium":
        o += (
            f'<circle cx="128" cy="128" r="72" fill="none" stroke="url(#metal)" stroke-width="18" filter="url(#ds2)"/>'
            f'<path d="M128 94H192M98 144L66 90M158 144L128 200" stroke="url(#glyph)" stroke-width="10"/>'
            f'<circle cx="128" cy="128" r="26" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2"/>'
        )
        return o
    o += (
        f'<g filter="url(#ds2)">'
        f'<circle cx="128" cy="128" r="70" fill="url(#plate)" stroke="url(#metal)" stroke-width="7"/>'
        f'<ellipse cx="128" cy="128" rx="34" ry="70" fill="none" stroke="url(#metal)" stroke-width="5"/>'
        f'<path d="M60 104H196M60 152H196M128 58V198" fill="none" stroke="url(#metal)" stroke-width="5"/>'
        f'<ellipse cx="128" cy="128" rx="90" ry="28" transform="rotate(-28 128 128)" fill="none" stroke="url(#metalh)" stroke-width="6.5"/>'
        f'<circle cx="190" cy="86" r="8" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.5"/>'
        f"</g>"
    )
    return o


def art_mail(p):
    o = tile_shell(p, "pebble", inset_frame=False)
    o += (
        f'<path d="M26 208L104 128M230 208L152 128" fill="none" stroke="{p["m_edge"]}" stroke-width="3.5" opacity="0.5"/>'
        f'<path d="M24 54L128 142L232 54" fill="none" stroke="{p["shadow"]}" stroke-width="9" opacity="0.45"/>'
        f'<path d="M24 50L128 138L232 50" fill="none" stroke="url(#metal)" stroke-width="5"/>'
        f'<circle cx="128" cy="136" r="18" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
        f'<circle cx="128" cy="136" r="8" fill="url(#plate)"/>'
    )
    return o


def art_calendar(p):
    o = tile_shell(p, "smooth")
    o += (
        f'<rect x="42" y="46" width="172" height="168" rx="22" fill="url(#plate)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
        f'<rect x="42" y="46" width="172" height="42" rx="18" fill="url(#metalv)"/>'
        f'<rect x="78" y="30" width="16" height="32" rx="8" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
        f'<rect x="162" y="30" width="16" height="32" rx="8" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
        f'<line x1="46" y1="150" x2="210" y2="150" stroke="{p["shadow"]}" stroke-width="3" opacity="0.5"/>'
        f'<path d="M74 128C74 110 112 110 112 128C112 144 74 158 74 184H114" fill="none" stroke="url(#glyph)" stroke-width="13" filter="url(#ds2)"/>'
        f'<circle cx="158" cy="132" r="17" fill="none" stroke="url(#glyph)" stroke-width="12"/>'
        f'<circle cx="158" cy="166" r="19" fill="none" stroke="url(#glyph)" stroke-width="12"/>'
    )
    return o


def art_clock(p):
    o = tile_shell(p, "brushed")
    o += f'<circle cx="128" cy="128" r="84" fill="url(#plate)" stroke="url(#metal)" stroke-width="6" filter="url(#ds2)"/>'
    for i in range(12):
        ang = i * math.pi / 6
        r1 = 64 if i % 3 == 0 else 70
        r2 = 78
        w = 4.5 if i % 3 == 0 else 2.2
        o += (
            f'<line x1="{128 + r1 * math.cos(ang):.1f}" y1="{128 + r1 * math.sin(ang):.1f}" '
            f'x2="{128 + r2 * math.cos(ang):.1f}" y2="{128 + r2 * math.sin(ang):.1f}" '
            f'stroke="url(#glyph)" stroke-width="{w}"/>'
        )
    o += (
        f'<line x1="128" y1="128" x2="90" y2="98" stroke="url(#glyph)" stroke-width="9"/>'
        f'<line x1="128" y1="128" x2="174" y2="90" stroke="url(#glyph)" stroke-width="6"/>'
        f'<line x1="128" y1="128" x2="144" y2="184" stroke="{p["rim_top"]}" stroke-width="3"/>'
        f'<circle cx="128" cy="128" r="9" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
    )
    return o


def art_calculator(p):
    o = tile_shell(p, "smooth")
    o += (
        f'<rect x="46" y="42" width="164" height="44" rx="10" fill="url(#screen)" stroke="{p["rim_top"]}" stroke-width="1.4"/>'
        f'<path d="M148 58H194M148 72H182" stroke="{p["screen_ink"]}" stroke-width="4" opacity="0.85"/>'
    )
    for row in range(3):
        for col in range(4):
            x = 48 + col * 42
            y = 100 + row * 38
            h = 70 if (row == 1 and col == 3) else 30
            if row == 2 and col == 3:
                continue
            o += (
                f'<rect x="{x}" y="{y}" width="34" height="{h}" rx="7" fill="url(#metalv)" '
                f'stroke="{p["m_edge"]}" stroke-width="1.4" filter="url(#ds2)"/>'
                f'<circle cx="{x + 17}" cy="{y + h / 2}" r="3.2" fill="{p["glyph_lo"]}"/>'
            )
    return o


def art_notes(p, style="kate"):
    o = tile_shell(p, "pebble")
    o += f'<rect x="48" y="42" width="160" height="172" rx="14" fill="url(#paper)" stroke="{p["m_edge"]}" stroke-width="1.8" filter="url(#ds2)"/>'
    for y in range(76, 198, 22):
        o += f'<line x1="64" y1="{y}" x2="192" y2="{y}" stroke="{p["rim_top"]}" stroke-width="1.5" opacity="0.32"/>'
    if style == "knotes":
        for x in range(64, 198, 22):
            o += f'<circle cx="{x}" cy="54" r="5" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.2"/>'
    else:
        o += f'<rect x="48" y="42" width="160" height="24" rx="10" fill="url(#metalv)"/>'
    o += (
        f'<g transform="rotate(34 146 132)" filter="url(#ds2)">'
        f'<rect x="136" y="64" width="22" height="120" rx="6" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.8"/>'
        f'<path d="M136 184L147 210L158 184Z" fill="url(#glyph)"/>'
        f"</g>"
    )
    return o


def art_music(p):
    o = tile_shell(p, "flute")
    o += (
        f'<g filter="url(#ds)">'
        f'<path d="M106 164V80L180 66V150" fill="none" stroke="url(#metal)" stroke-width="15"/>'
        f'<ellipse cx="92" cy="170" rx="22" ry="16" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2"/>'
        f'<ellipse cx="166" cy="156" rx="22" ry="16" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2"/>'
        f"</g>"
    )
    return o


def art_video(p):
    o = tile_shell(p, "smooth")
    o += (
        f'<circle cx="128" cy="128" r="78" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2.2" filter="url(#ds)"/>'
        f'<circle cx="128" cy="128" r="18" fill="url(#tile)" stroke="{p["rim_top"]}" stroke-width="2"/>'
    )
    for i in range(5):
        ang = i * 2 * math.pi / 5 - math.pi / 2
        cx = 128 + 45 * math.cos(ang)
        cy = 128 + 45 * math.sin(ang)
        o += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="17" fill="url(#tile)" stroke="{p["m_edge"]}" stroke-width="1.8"/>'
    return o


def art_photos(p):
    o = tile_shell(p, "pebble")
    o += (
        f'<rect x="38" y="50" width="180" height="156" rx="14" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
        f'<rect x="52" y="78" width="152" height="100" rx="6" fill="url(#plate)"/>'
        f'<path d="M56 174L100 118L134 154L158 130L200 174Z" fill="url(#glyph)"/>'
        f'<circle cx="168" cy="102" r="12" fill="url(#metal)"/>'
    )
    for x in range(52, 200, 22):
        o += (
            f'<rect x="{x}" y="58" width="12" height="12" rx="2" fill="url(#tile)"/>'
            f'<rect x="{x}" y="186" width="12" height="12" rx="2" fill="url(#tile)"/>'
        )
    return o


def art_camera(p):
    o = tile_shell(p, "pebble")
    o += (
        f'<rect x="48" y="52" width="44" height="20" rx="6" fill="url(#metal)"/>'
        f'<circle cx="128" cy="134" r="66" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2.4" filter="url(#ds)"/>'
        f'<circle cx="128" cy="134" r="50" fill="url(#screen)" stroke="{p["rim_top"]}" stroke-width="2"/>'
        f'<circle cx="128" cy="134" r="32" fill="none" stroke="{p["rim_top"]}" stroke-width="2" opacity="0.45"/>'
        f'<circle cx="128" cy="134" r="16" fill="url(#plate)"/>'
        f'<circle cx="114" cy="118" r="8" fill="#ffffff" opacity="0.5"/>'
        f'<circle cx="192" cy="68" r="9" fill="url(#metal)"/>'
    )
    return o


def art_krita(p):
    o = tile_shell(p, "smooth")
    pal = "M128 52C72 52 44 104 64 152C80 190 128 204 142 182C150 170 134 156 148 144C162 132 200 152 206 122C214 82 174 52 128 52Z"
    o += f'<path d="{pal}" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds)"/>'
    for cx, cy in [(94, 96), (132, 82), (168, 96), (92, 138)]:
        o += f'<circle cx="{cx}" cy="{cy}" r="11" fill="url(#tile)" stroke="{p["rim_top"]}" stroke-width="1.2"/>'
    o += (
        f'<g transform="rotate(42 140 132)" filter="url(#ds2)">'
        f'<rect x="132" y="44" width="16" height="126" rx="7" fill="url(#glyph)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
        f'<path d="M132 170H148Q156 196 140 208Q124 196 132 170Z" fill="url(#metal)"/>'
        f"</g>"
    )
    return o


def art_code(p):
    o = tile_shell(p, "flute")
    for cx, cy in [(44, 44), (212, 44), (44, 212), (212, 212)]:
        o += screw(cx, cy, 4.0, p)
    o += (
        f'<path d="M98 92L58 128L98 164M158 92L198 128L158 164M140 82L116 174" '
        f'fill="none" stroke="url(#metal)" stroke-width="14" filter="url(#ds)"/>'
    )
    return o


def art_monitor(p):
    o = tile_shell(p, "smooth")
    o += (
        f'<rect x="38" y="46" width="180" height="152" rx="22" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
        f'<rect x="52" y="60" width="152" height="106" rx="14" fill="url(#screen)" stroke="{p["rim_top"]}" stroke-width="1.4"/>'
        f'<path d="M60 116H90L104 88L120 142L138 78L152 128L164 116H196" fill="none" stroke="{p["screen_ink"]}" stroke-width="6"/>'
        f'<circle cx="174" cy="182" r="6" fill="url(#plate)"/>'
        f'<circle cx="192" cy="182" r="6" fill="url(#plate)"/>'
        f'<rect x="58" y="178" width="38" height="8" rx="4" fill="url(#plate)"/>'
    )
    return o


def art_software(p):
    o = tile_shell(p, "smooth")
    o += (
        f'<rect x="42" y="42" width="172" height="172" rx="18" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
        f'<rect x="60" y="60" width="136" height="136" rx="10" fill="url(#plate)" stroke="{p["rim_top"]}" stroke-width="1.4"/>'
        f'<path d="M66 66L190 190M190 66L66 190" stroke="url(#metal)" stroke-width="18"/>'
        f'<path d="M66 66L190 190M190 66L66 190" stroke="{p["m_edge"]}" stroke-width="2"/>'
    )
    for cx, cy in [(52, 52), (204, 52), (52, 204), (204, 204)]:
        o += screw(cx, cy, 4.4, p)
    return o


def art_vault(p):
    o = tile_shell(p, "pebble")
    o += (
        f'<path d="M84 118V82A44 44 0 0 1 172 82V118" fill="none" stroke="url(#metal)" stroke-width="18" filter="url(#ds2)"/>'
        f'<rect x="54" y="108" width="148" height="104" rx="22" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds)"/>'
        f'<circle cx="128" cy="160" r="34" fill="url(#plate)" stroke="{p["rim_top"]}" stroke-width="2"/>'
        f'<circle cx="128" cy="160" r="14" fill="url(#glyph)"/>'
    )
    return o


def art_archive(p):
    o = tile_shell(p, "pebble")
    o += (
        f'<rect {FRAME_RECT} fill="none" stroke="{p["stitch"]}" stroke-width="2" stroke-dasharray="6 6" opacity="0.68"/>'
        f'<rect x="38" y="84" width="180" height="18" rx="6" fill="url(#plate)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
    )
    for x in range(48, 208, 12):
        o += f'<rect x="{x}" y="89" width="6" height="8" rx="1" fill="url(#metal)"/>'
    o += (
        f'<rect x="164" y="86" width="22" height="46" rx="8" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.8" filter="url(#ds2)"/>'
        f'<circle cx="175" cy="120" r="5" fill="url(#tile)"/>'
    )
    return o


def art_trash(p, full=False):
    o = tile_shell(p, "smooth")
    if full:
        o += f'<path d="M82 68L106 42L144 50L166 72Z" fill="url(#paper)" stroke="{p["m_edge"]}" stroke-width="1.8"/>'
    o += (
        f'<path d="M68 74H188L172 204Q128 218 84 204Z" fill="url(#metalv)" stroke="{p["m_edge"]}" stroke-width="2" filter="url(#ds2)"/>'
        f'<ellipse cx="128" cy="74" rx="62" ry="14" fill="url(#plate)" stroke="{p["rim_top"]}" stroke-width="2"/>'
    )
    for row in range(4):
        for col in range(5):
            o += f'<circle cx="{92 + col * 18}" cy="{104 + row * 24}" r="4.5" fill="url(#tile)" opacity="0.82"/>'
    return o


def art_apps_grid(p):
    o = tile_shell(p, "smooth")
    for row in range(2):
        for col in range(2):
            x = 50 + col * 84
            y = 50 + row * 84
            o += (
                f'<rect x="{x}" y="{y}" width="72" height="72" rx="16" fill="url(#metalv)" '
                f'stroke="{p["m_edge"]}" stroke-width="1.8" filter="url(#ds2)"/>'
                f'<rect x="{x + 18}" y="{y + 28}" width="36" height="16" rx="8" fill="url(#plate)"/>'
            )
    return o


def art_search(p):
    o = tile_shell(p, "smooth")
    o += (
        f'<circle cx="128" cy="128" r="78" fill="url(#plate)" stroke="url(#metal)" stroke-width="6" filter="url(#ds2)"/>'
        f'<circle cx="128" cy="128" r="52" fill="none" stroke="{p["rim_top"]}" stroke-width="1.8" opacity="0.45"/>'
        f'<circle cx="128" cy="128" r="26" fill="none" stroke="{p["rim_top"]}" stroke-width="1.8" opacity="0.45"/>'
        f'<path d="M128 50V206M50 128H206" stroke="{p["rim_top"]}" stroke-width="1.5" opacity="0.35"/>'
        f'<path d="M128 128L180 80" stroke="url(#glyph)" stroke-width="5"/>'
        f'<circle cx="158" cy="100" r="7" fill="url(#metal)"/>'
    )
    return o


def art_containers(p):
    o = tile_shell(p, "smooth")
    for dx, dy in [(0, -38), (-36, 22), (36, 22)]:
        x, y = 128 + dx, 126 + dy
        o += (
            f'<g filter="url(#ds2)">'
            f'<path d="M{x} {y - 24}L{x + 34} {y - 7}L{x} {y + 10}L{x - 34} {y - 7}Z" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
            f'<path d="M{x - 34} {y - 7}L{x} {y + 10}V{y + 40}L{x - 34} {y + 23}Z" fill="url(#plate)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
            f'<path d="M{x + 34} {y - 7}L{x} {y + 10}V{y + 40}L{x + 34} {y + 23}Z" fill="url(#glyph)" stroke="{p["m_edge"]}" stroke-width="1.6"/>'
            f"</g>"
        )
    return o


def art_document(p, raw_glyph):
    page = "M46 28Q46 18 56 18H156L210 72V226Q210 236 200 236H56Q46 236 46 226Z"
    o = (
        f'<path d="{page}" fill="url(#paper)" stroke="url(#rim)" stroke-width="2.4" filter="url(#ds)"/>'
        f'<path d="M156 18V62Q156 72 166 72H210Z" fill="url(#metal)" stroke="{p["m_edge"]}" stroke-width="1.5"/>'
    )
    if p["glass"]:
        o += f'<path d="{page}" fill="url(#sheen)"/>'
    o += embossed_glyph(raw_glyph, p, 128, 146, 98)
    return o


HERO_APPS = {
    "start-here-kde-plasma": art_tanux,
    "org.kde.plasma.kickoff": art_tanux,
    "tanux-logo": art_tanux,
    "ag-dark": art_tanux,
    "ag-light": art_tanux,
    "ag-glass": art_tanux,
    "system-file-manager": art_files_folder_hero,
    "dolphin": art_files_folder_hero,
    "org.kde.dolphin": art_files_folder_hero,
    "utilities-terminal": lambda p: art_terminal(p, ">_"),
    "konsole": lambda p: art_terminal(p, ">_"),
    "Alacritty": lambda p: art_terminal(p, "A"),
    "alacritty": lambda p: art_terminal(p, "A"),
    "wezterm": lambda p: art_terminal(p, "W"),
    "systemsettings": art_settings,
    "preferences-system": art_settings,
    "internet-web-browser": lambda p: art_browser(p, "globe"),
    "firefox": lambda p: art_browser(p, "firefox"),
    "google-chrome": lambda p: art_browser(p, "chrome"),
    "chromium": lambda p: art_browser(p, "chromium"),
    "internet-mail": art_mail,
    "thunderbird": art_mail,
    "office-calendar": art_calendar,
    "clock": art_clock,
    "accessories-calculator": art_calculator,
    "kcalc": art_calculator,
    "accessories-text-editor": lambda p: art_notes(p, "kate"),
    "kate": lambda p: art_notes(p, "kate"),
    "knotes": lambda p: art_notes(p, "knotes"),
    "utilities-search": art_search,
    "multimedia-player": art_music,
    "elisa": art_music,
    "multimedia-video-player": art_video,
    "haruna": art_video,
    "vlc": art_video,
    "preferences-desktop-wallpaper": art_photos,
    "koko": art_photos,
    "camera-photo": art_camera,
    "spectacle": art_camera,
    "krita": art_krita,
    "gimp": art_krita,
    "applications-graphics": art_krita,
    "vscode": art_code,
    "code": art_code,
    "utilities-system-monitor": art_monitor,
    "system-software-install": art_software,
    "system-lock-screen": art_vault,
    "docker": art_containers,
    "ark": art_archive,
    "org.kde.ark": art_archive,
    "applications-all": art_apps_grid,
    "applications-other": art_apps_grid,
}


def render_scalable(variant, cat, name):
    p = PALETTES[variant]
    if cat == "places" and name.startswith("folder"):
        badge = ""
        if name != "folder":
            raw = ip.glyph("places", name)
            m = re.match(r'.*?<g transform="translate\([^"]+">(.+)</g>\s*$', raw, re.DOTALL)
            badge = m[1] if m else raw
            if name == "folder-projects":
                badge = (
                    '<rect x="2" y="3" width="20" height="18" rx="3" fill="none" stroke="currentColor" stroke-width="2"/>'
                    '<path d="M7 8V16M12 8V12M17 8V14" stroke="currentColor" stroke-width="2.4" fill="none"/>'
                )
        return document(name, art_folder(p, badge), p, size=256)
    if cat == "places" and name == "user-trash":
        return document(name, art_trash(p, full=False), p, size=256)
    if cat == "places" and name == "user-trash-full":
        return document(name, art_trash(p, full=True), p, size=256)
    if cat == "apps" and name in HERO_APPS:
        return document(name, HERO_APPS[name](p), p, size=256)
    raw = ip.glyph(cat, name)
    if cat == "mimetypes":
        return document(name, art_document(p, raw), p, size=256)
    tex = {
        "apps": "pebble",
        "devices": "flute",
        "categories": "hatch",
        "places": "pebble",
        "emblems": "smooth",
    }.get(cat, "smooth")
    body = tile_shell(p, tex) + embossed_glyph(raw, p, 128, 128, 120)
    return document(name, body, p, size=256)
