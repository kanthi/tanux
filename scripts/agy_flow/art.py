"""High-craft freeform Linux SVG artwork for the AGY Flow KDE icon family.

Zero squircles, zero uniform tile containers: every icon uses its own clean,
recognizable freeform silhouette on a 256x256 optical grid across four themes:
- agy-flow:        Glacier Glass (layered translucent mineral glass planes)
- agy-flow-wire:   Mono Wire (precision adaptive monoline + duotone fill accents)
- agy-flow-nordic: Nordic Paper (warm Scandinavian matte paper cutouts)
- agy-flow-neon:   Prism Neon (smoked translucent cores + electric rim glows)
"""

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import icon_parity as ip  # noqa: E402


THEMES = {
    "agy-flow": {
        "mode": "glass",
        "ink": "#f1f5f9",
        "primary": "#38bdf8",
        "secondary": "#2dd4bf",
        "accent": "#818cf8",
        "warm": "#fbbf24",
        "rose": "#f472b6",
        "emerald": "#34d399",
        "slate_hi": "#475569",
        "slate_lo": "#0f172a",
        "paper_hi": "#f8fafc",
        "paper_lo": "#e2e8f0",
        "folder_back": "#0284c7",
        "folder_front_hi": "#7dd3fc",
        "folder_front_lo": "#0ea5e9",
        "shadow": "#020617",
        "shadow_op": "0.34",
        "dark": True,
    },
    "agy-flow-wire": {
        "mode": "mono",
        "ink": "#f1f5f9",
        "primary": "#38bdf8",
        "secondary": "#2dd4bf",
        "accent": "#a78bfa",
        "warm": "#fbbf24",
        "rose": "#f472b6",
        "emerald": "#34d399",
        "slate_hi": "#e2e8f0",
        "slate_lo": "#94a3b8",
        "paper_hi": "#f8fafc",
        "paper_lo": "#cbd5e1",
        "folder_back": "#38bdf8",
        "folder_front_hi": "#38bdf8",
        "folder_front_lo": "#38bdf8",
        "shadow": "#000000",
        "shadow_op": "0.22",
        "dark": True,
    },
    "agy-flow-nordic": {
        "mode": "nordic",
        "ink": "#f5f0e6",
        "primary": "#6387ac",
        "secondary": "#6b9e78",
        "accent": "#d97757",
        "warm": "#e2b45a",
        "rose": "#c96f63",
        "emerald": "#6b9e78",
        "slate_hi": "#3b4352",
        "slate_lo": "#252b34",
        "paper_hi": "#f5f0e6",
        "paper_lo": "#dfd7c9",
        "folder_back": "#466586",
        "folder_front_hi": "#7397bc",
        "folder_front_lo": "#5b7fa6",
        "shadow": "#1a1714",
        "shadow_op": "0.28",
        "dark": True,
    },
    "agy-flow-neon": {
        "mode": "neon",
        "ink": "#f8fafc",
        "primary": "#22d3ee",
        "secondary": "#4ade80",
        "accent": "#a78bfa",
        "warm": "#fbbf24",
        "rose": "#f472b6",
        "emerald": "#4ade80",
        "slate_hi": "#1e293b",
        "slate_lo": "#0b1220",
        "paper_hi": "#0f172a",
        "paper_lo": "#0b1220",
        "folder_back": "#0b1220",
        "folder_front_hi": "#22d3ee",
        "folder_front_lo": "#0ea5e9",
        "shadow": "#000000",
        "shadow_op": "0.48",
        "dark": True,
    },
}

FOLDER_TINTS = {
    "folder": ("#0284c7", "#7dd3fc", "#0ea5e9"),
    "user-home": ("#0369a1", "#7dd3fc", "#0ea5e9"),
    "folder-downloads": ("#0f766e", "#5eead4", "#14b8a6"),
    "folder-documents": ("#4338ca", "#a5b4fc", "#6366f1"),
    "folder-desktop": ("#0369a1", "#67e8f9", "#06b6d4"),
    "folder-music": ("#9d174d", "#f9a8d4", "#ec4899"),
    "folder-pictures": ("#047857", "#6ee7b7", "#10b981"),
    "folder-videos": ("#6d28d9", "#c4b5fd", "#8b5cf6"),
    "folder-projects": ("#b45309", "#fcd34d", "#f59e0b"),
}


def mix(hex_a: str, hex_b: str, t: float) -> str:
    a = bytes.fromhex(hex_a.lstrip("#"))
    b = bytes.fromhex(hex_b.lstrip("#"))
    return "#" + bytes(round(x * (1 - t) + y * t) for x, y in zip(a, b)).hex()


def base_defs(p, accent=None):
    ac = accent or p["primary"]
    ac_hi = mix(ac, "#ffffff", 0.36)
    ac_lo = mix(ac, "#000000", 0.28)
    return f"""<defs>
  <filter id="ds" x="-16%" y="-16%" width="132%" height="138%">
    <feDropShadow dx="0" dy="6" stdDeviation="5" flood-color="{p['shadow']}" flood-opacity="{p['shadow_op']}"/>
  </filter>
  <linearGradient id="g_pri" x1="0" y1="0" x2="0.85" y2="1">
    <stop offset="0%" stop-color="{p['primary']}"/>
    <stop offset="100%" stop-color="{p['accent']}"/>
  </linearGradient>
  <linearGradient id="g_ac" x1="0" y1="0" x2="0.3" y2="1">
    <stop offset="0%" stop-color="{ac_hi}"/>
    <stop offset="55%" stop-color="{ac}"/>
    <stop offset="100%" stop-color="{ac_lo}"/>
  </linearGradient>
  <linearGradient id="g_slate" x1="0" y1="0" x2="0.2" y2="1">
    <stop offset="0%" stop-color="{p['slate_hi']}"/>
    <stop offset="100%" stop-color="{p['slate_lo']}"/>
  </linearGradient>
  <linearGradient id="g_paper" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{p['paper_hi']}"/>
    <stop offset="100%" stop-color="{p['paper_lo']}"/>
  </linearGradient>
  <linearGradient id="g_sheen" x1="0" y1="0" x2="0.6" y2="1">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.58"/>
    <stop offset="45%" stop-color="#ffffff" stop-opacity="0.12"/>
    <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="g_rose" x1="0" y1="0" x2="0.8" y2="1">
    <stop offset="0%" stop-color="{p['rose']}"/>
    <stop offset="100%" stop-color="{p['accent']}"/>
  </linearGradient>
  <linearGradient id="g_em" x1="0" y1="0" x2="0.6" y2="1">
    <stop offset="0%" stop-color="{mix(p['emerald'], '#ffffff', 0.3)}"/>
    <stop offset="100%" stop-color="{mix(p['emerald'], '#000000', 0.25)}"/>
  </linearGradient>
</defs>"""


def document(title: str, body: str, p: dict, accent: str | None = None, size: int = 256) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 256 256" stroke-linecap="round" stroke-linejoin="round">\n'
        f"<title>{title}</title>\n{base_defs(p, accent)}\n{body}\n</svg>\n"
    )


# ---------------------------------------------------------------------------
# Hero Freeform Linux Silhouettes (Zero Squircles)
# ---------------------------------------------------------------------------


def art_launcher(p):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M128 24L214 73.5V172.5L128 222L42 172.5V73.5L128 24Z" '
            f'fill="none" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<path d="M128 24V123M214 73.5L128 123M42 73.5L128 123" '
            f'stroke="{p["ink"]}" stroke-opacity="0.45" stroke-width="7"/>'
            f'<circle cx="128" cy="123" r="28" fill="{p["primary"]}" fill-opacity="0.22" '
            f'stroke="{p["primary"]}" stroke-width="9"/>'
            f"</g>"
        )
    if m == "nordic":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M128 24L216 74V174L128 224L40 174V74L128 24Z" fill="#d97757"/>'
            f'<path d="M128 24L216 74L128 124L40 74L128 24Z" fill="#f2c6b4"/>'
            f'<path d="M128 124L216 74V174L128 224V124Z" fill="#b85a3d"/>'
            f'<circle cx="128" cy="124" r="30" fill="#f5f0e6"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M128 24L216 74.8V177.2L128 228L40 177.2V74.8L128 24Z" '
            f'fill="#0b1220" fill-opacity="0.86" stroke="{p["primary"]}" stroke-width="10"/>'
            f'<path d="M128 56L184 88.5V154.5L128 187L72 154.5V88.5L128 56Z" '
            f'fill="{p["primary"]}" fill-opacity="0.16" stroke="{p["rose"]}" stroke-width="7"/>'
            f'<circle cx="128" cy="123" r="20" fill="{p["primary"]}"/>'
            f"</g>"
        )
    # Glacier Glass (flagship)
    return (
        f'<g filter="url(#ds)">'
        f'<path d="M128 22L218 73.5V176.5L128 228L38 176.5V73.5L128 22Z" '
        f'fill="url(#g_pri)" fill-opacity="0.24" stroke="url(#g_pri)" stroke-width="9"/>'
        f'<path d="M128 50L192 87L128 125L64 87L128 50Z" fill="#ffffff" fill-opacity="0.72"/>'
        f'<path d="M64 87L128 125V200L64 162.5V87Z" fill="{p["primary"]}" fill-opacity="0.82"/>'
        f'<path d="M192 87L128 125V200L192 162.5V87Z" fill="{p["accent"]}" fill-opacity="0.76"/>'
        f'<circle cx="128" cy="125" r="22" fill="#f8fafc" fill-opacity="0.96"/>'
        f"</g>"
    )


def art_folder(p, name="folder", badge_glyph=""):
    m = p["mode"]
    back, f_hi, f_lo = FOLDER_TINTS.get(name, (p["folder_back"], p["folder_front_hi"], p["folder_front_lo"]))
    if m == "mono":
        accent = f_lo if name != "folder" else p["primary"]
        o = (
            f'<g filter="url(#ds)">'
            f'<path d="M28 72C28 58 39 47 53 47H98L118 72H203C217 72 228 83 228 97V186C228 200 217 211 203 211H53C39 211 28 200 28 186V72Z" '
            f'fill="{accent}" fill-opacity="0.14" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<path d="M28 98H228" stroke="{p["ink"]}" stroke-opacity="0.42" stroke-width="8"/>'
        )
        if badge_glyph:
            g = badge_glyph.replace("currentColor", accent)
            o += f'<g transform="translate(88 114) scale(3.33)">{g}</g>'
        else:
            o += f'<path d="M98 148H158" stroke="{accent}" stroke-width="11"/>'
        return o + "</g>"

    if m == "nordic":
        n_map = {
            "folder-downloads": ("#4c7a59", "#6b9e78"),
            "folder-documents": ("#b58536", "#e2b45a"),
            "folder-music": ("#a65249", "#d97757"),
            "folder-pictures": ("#4c7a59", "#85b893"),
            "folder-videos": ("#5c5478", "#847ba6"),
            "folder-projects": ("#b85a3d", "#d97757"),
        }
        nb, nf = n_map.get(name, ("#466586", "#6387ac"))
        o = (
            f'<g filter="url(#ds)">'
            f'<path d="M28 68C28 54 39 44 53 44H100L122 68H203C217 68 228 79 228 93V184C228 198 217 208 203 208H53C39 208 28 198 28 184V68Z" fill="{nb}"/>'
            f'<rect x="52" y="72" width="152" height="38" rx="10" fill="#f5f0e6"/>'
            f'<path d="M28 100C28 91 35 84 44 84H212C221 84 228 91 228 100V184C228 198 217 208 203 208H53C39 208 28 198 28 184V100Z" fill="{nf}"/>'
        )
        if badge_glyph:
            g = badge_glyph.replace("currentColor", "#f5f0e6")
            o += f'<g transform="translate(88 108) scale(3.33)">{g}</g>'
        else:
            o += '<rect x="92" y="136" width="72" height="14" rx="7" fill="#dce6f0"/>'
        return o + "</g>"

    if m == "neon":
        edge = f_hi if name != "folder" else p["primary"]
        o = (
            f'<g filter="url(#ds)">'
            f'<path d="M28 68C28 54 39 44 53 44H100L122 68H203C217 68 228 79 228 93V184C228 198 217 208 203 208H53C39 208 28 198 28 184V68Z" '
            f'fill="#0b1220" fill-opacity="0.86" stroke="{edge}" stroke-width="10"/>'
            f'<path d="M32 96H224" stroke="{edge}" stroke-opacity="0.55" stroke-width="7"/>'
        )
        if badge_glyph:
            g = badge_glyph.replace("currentColor", edge)
            o += f'<g transform="translate(88 112) scale(3.33)">{g}</g>'
        else:
            o += f'<rect x="88" y="138" width="80" height="15" rx="7.5" fill="{edge}"/>'
        return o + "</g>"

    # Glacier Glass (flagship)
    o = (
        f'<defs><linearGradient id="fl_f" x1="0" y1="0" x2="0.4" y2="1">'
        f'<stop offset="0%" stop-color="{f_hi}" stop-opacity="0.96"/>'
        f'<stop offset="100%" stop-color="{f_lo}" stop-opacity="0.92"/>'
        f"</linearGradient></defs>"
        f'<g filter="url(#ds)">'
        f'<path d="M28 68C28 54 39 44 53 44H99C106 44 113 47 117 53L130 68H203C217 68 228 79 228 93V184C228 198 217 208 203 208H53C39 208 28 198 28 184V68Z" fill="{back}"/>'
        f'<rect x="52" y="76" width="152" height="32" rx="12" fill="#e0f2fe" fill-opacity="0.88"/>'
        f'<path d="M28 104C28 93 37 84 48 84H208C219 84 228 93 228 104V184C228 198 217 208 203 208H53C39 208 28 198 28 184V104Z" fill="url(#fl_f)"/>'
        f'<path d="M48 88H208" stroke="#ffffff" stroke-opacity="0.68" stroke-width="6"/>'
    )
    if badge_glyph:
        g = badge_glyph.replace("currentColor", "#f8fafc")
        o += f'<g transform="translate(88 108) scale(3.33)" opacity="0.95">{g}</g>'
    else:
        o += '<rect x="96" y="134" width="64" height="13" rx="6.5" fill="#ffffff" fill-opacity="0.58"/>'
    return o + "</g>"


def art_terminal(p, prompt=">_"):
    m = p["mode"]
    if m == "mono":
        o = (
            f'<g filter="url(#ds)">'
            f'<rect x="26" y="52" width="204" height="152" rx="26" fill="{p["ink"]}" fill-opacity="0.08" stroke="{p["ink"]}" stroke-width="10"/>'
        )
    elif m == "neon":
        o = (
            f'<g filter="url(#ds)">'
            f'<rect x="24" y="52" width="208" height="152" rx="28" fill="#0b1220" fill-opacity="0.88" stroke="{p["emerald"]}" stroke-width="10"/>'
        )
    else:
        o = (
            f'<g filter="url(#ds)">'
            f'<rect x="24" y="52" width="208" height="152" rx="28" fill="url(#g_slate)" stroke="#94a3b8" stroke-opacity="0.36" stroke-width="6"/>'
            f'<path d="M28 80C28 66 38 56 52 56H204C218 56 228 66 228 80V88H28V80Z" fill="#ffffff" fill-opacity="0.08"/>'
            f'<circle cx="54" cy="72" r="6.5" fill="#fb7185"/>'
            f'<circle cx="76" cy="72" r="6.5" fill="#fbbf24"/>'
            f'<circle cx="98" cy="72" r="6.5" fill="#34d399"/>'
        )
    if prompt == ">_":
        o += (
            f'<path d="M60 118L94 144L60 170" fill="none" stroke="{p["emerald"]}" stroke-width="14"/>'
            f'<path d="M114 170H172" fill="none" stroke="{p["primary"] if m != "nordic" else p["warm"]}" stroke-width="14"/>'
        )
    elif prompt == "A":
        o += (
            f'<path d="M128 96L164 178H146L128 134L110 178H92Z" fill="{p["rose"]}"/>'
            f'<path d="M128 144L140 172L128 188L116 172Z" fill="{p["primary"]}"/>'
        )
    else:
        o += (
            f'<path d="M62 118L88 144L62 170M102 118L128 144L102 170M144 170H186" '
            f'fill="none" stroke="{p["primary"]}" stroke-width="12"/>'
        )
    return o + "</g>"


def art_browser(p, variant="globe"):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<circle cx="128" cy="128" r="90" fill="none" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<ellipse cx="128" cy="128" rx="40" ry="90" fill="none" stroke="{p["ink"]}" stroke-opacity="0.4" stroke-width="8"/>'
            f'<path d="M40 128H216" stroke="{p["ink"]}" stroke-opacity="0.4" stroke-width="8"/>'
            f'<path d="M166 90L142 142L90 166L114 114L166 90Z" fill="{p["primary"]}" fill-opacity="0.28" stroke="{p["primary"]}" stroke-width="8"/>'
            f"</g>"
        )
    if m == "nordic":
        return (
            f'<g filter="url(#ds)">'
            f'<circle cx="128" cy="128" r="96" fill="#5b7fa6"/>'
            f'<circle cx="128" cy="128" r="66" fill="#f5f0e6"/>'
            f'<path d="M172 84L142 142L84 172L114 114L172 84Z" fill="#d97757"/>'
            f'<path d="M84 172L142 142L114 114L84 172Z" fill="#3b4352"/>'
            f'<circle cx="128" cy="128" r="11" fill="#f5f0e6"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<circle cx="128" cy="128" r="92" fill="#0b1220" fill-opacity="0.86" stroke="{p["rose"]}" stroke-width="11"/>'
            f'<circle cx="128" cy="128" r="56" fill="none" stroke="{p["primary"]}" stroke-opacity="0.55" stroke-width="7"/>'
            f'<path d="M172 84L142 142L84 172L114 114L172 84Z" fill="{p["primary"]}"/>'
            f"</g>"
        )
    if variant == "firefox":
        return (
            f'<g filter="url(#ds)">'
            f'<circle cx="128" cy="128" r="90" fill="url(#g_pri)" fill-opacity="0.24" stroke="url(#g_rose)" stroke-width="14"/>'
            f'<path d="M174 58C214 86 218 148 180 186C142 224 76 216 54 166C42 136 52 94 78 72C68 106 84 138 114 148C140 156 168 140 172 114C176 92 162 72 142 66Z" fill="url(#g_rose)" fill-opacity="0.92"/>'
            f'<circle cx="124" cy="118" r="24" fill="#38bdf8" fill-opacity="0.92"/>'
            f"</g>"
        )
    if variant in ("chrome", "chromium"):
        col = "#38bdf8" if variant == "chromium" else "#34d399"
        return (
            f'<g filter="url(#ds)">'
            f'<circle cx="128" cy="128" r="90" fill="{col}" fill-opacity="0.20" stroke="{col}" stroke-width="16"/>'
            f'<path d="M128 84H212M90 150L50 82M166 150L128 216" stroke="{p["accent"]}" stroke-width="12"/>'
            f'<circle cx="128" cy="128" r="36" fill="#f8fafc"/>'
            f'<circle cx="128" cy="128" r="24" fill="{col}"/>'
            f"</g>"
        )
    return (
        f'<g filter="url(#ds)">'
        f'<circle cx="128" cy="128" r="92" fill="url(#g_pri)" fill-opacity="0.20" stroke="url(#g_pri)" stroke-width="17"/>'
        f'<ellipse cx="128" cy="128" rx="44" ry="90" fill="none" stroke="#bae6fd" stroke-opacity="0.55" stroke-width="7"/>'
        f'<path d="M40 128H216" stroke="#bae6fd" stroke-opacity="0.55" stroke-width="7"/>'
        f'<path d="M168 88L142 142L88 168L114 114L168 88Z" fill="#f8fafc"/>'
        f'<path d="M168 88L142 142L114 114L168 88Z" fill="{p["primary"]}"/>'
        f'<circle cx="128" cy="128" r="10" fill="#0f172a"/>'
        f"</g>"
    )


def art_code(p):
    m = p["mode"]
    c1 = p["ink"] if m == "mono" else ("#d97757" if m == "nordic" else p["primary"])
    c2 = p["ink"] if m == "mono" else ("#6387ac" if m == "nordic" else (p["rose"] if m == "neon" else p["accent"]))
    c3 = p["accent"] if m == "mono" else ("#e2b45a" if m == "nordic" else p["secondary"])
    w = 14 if m == "mono" else 22
    return (
        f'<g filter="url(#ds)">'
        f'<path d="M92 72L36 128L92 184" fill="none" stroke="{c1}" stroke-width="{w}"/>'
        f'<path d="M164 72L220 128L164 184" fill="none" stroke="{c2}" stroke-width="{w}"/>'
        f'<path d="M144 52L112 204" fill="none" stroke="{c3}" stroke-width="{w - 4}"/>'
        f"</g>"
    )


def gear_path(cx, cy, r_tip, r_root, teeth=8):
    pts = []
    step = 2 * math.pi / teeth
    for i in range(teeth):
        a0 = i * step
        for frac, r in ((0.0, r_root), (0.14, r_tip), (0.36, r_tip), (0.50, r_root)):
            ang = a0 + step * frac
            pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return "M" + "L".join(pts) + "Z"


def art_settings(p):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<circle cx="128" cy="128" r="40" fill="{p["primary"]}" fill-opacity="0.16" stroke="{p["primary"]}" stroke-width="10"/>'
            f'<path d="M128 28V56M128 200V228M28 128H56M200 128H228M57 57L77 77M179 179L199 199M199 57L179 77M77 179L57 199" stroke="{p["ink"]}" stroke-width="13"/>'
            f'<circle cx="128" cy="128" r="76" fill="none" stroke="{p["ink"]}" stroke-opacity="0.5" stroke-width="9" stroke-dasharray="24 20"/>'
            f"</g>"
        )
    d = gear_path(128, 128, 102, 82, 8)
    if m == "nordic":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="{d}" fill="#a69f95"/>'
            f'<circle cx="128" cy="128" r="44" fill="#f5f0e6"/>'
            f'<circle cx="128" cy="128" r="20" fill="#466586"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="{d}" fill="#0b1220" fill-opacity="0.86" stroke="{p["accent"]}" stroke-width="9"/>'
            f'<circle cx="128" cy="128" r="38" fill="none" stroke="{p["primary"]}" stroke-width="10"/>'
            f"</g>"
        )
    return (
        f'<defs><linearGradient id="st_m" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="#e2e8f0"/><stop offset="100%" stop-color="#64748b"/>'
        f"</linearGradient></defs>"
        f'<g filter="url(#ds)">'
        f'<path d="{d}" fill="url(#st_m)"/>'
        f'<circle cx="128" cy="128" r="42" fill="#0f172a" fill-opacity="0.72" stroke="{p["primary"]}" stroke-width="10"/>'
        f'<circle cx="128" cy="128" r="16" fill="#e0f2fe"/>'
        f"</g>"
    )


def art_discover(p):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M128 32L212 78V178L128 224L44 178V78L128 32Z" fill="{p["emerald"]}" fill-opacity="0.14" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<path d="M44 78L128 124L212 78M128 124V224" fill="none" stroke="{p["ink"]}" stroke-width="9"/>'
            f'<path d="M88 56L168 100" stroke="{p["emerald"]}" stroke-width="9"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M128 32L212 78V178L128 224L44 178V78L128 32Z" fill="#0b1220" fill-opacity="0.86" stroke="{p["emerald"]}" stroke-width="10"/>'
            f'<path d="M44 78L128 124L212 78M128 124V224" fill="none" stroke="{p["emerald"]}" stroke-opacity="0.7" stroke-width="8"/>'
            f'<path d="M88 56L168 100" stroke="{p["primary"]}" stroke-width="9"/>'
            f"</g>"
        )
    top = "#b5d1b9" if m == "nordic" else "#a7f3d0"
    left = "#6b9e78" if m == "nordic" else "#34d399"
    right = "#4c7a59" if m == "nordic" else "#047857"
    return (
        f'<g filter="url(#ds)">'
        f'<path d="M128 32L212 78L128 124L44 78L128 32Z" fill="{top}"/>'
        f'<path d="M44 78L128 124V224L44 178V78Z" fill="{left}"/>'
        f'<path d="M212 78L128 124V224L212 178V78Z" fill="{right}"/>'
        f'<path d="M88 54L172 100" stroke="#ffffff" stroke-opacity="0.75" stroke-width="9"/>'
        f"</g>"
    )


def art_monitor(p):
    m = p["mode"]
    track = "#c8c2b8" if m == "nordic" else ("#1e293b" if m == "neon" else "#334155")
    arc = p["rose"] if m == "neon" else p["secondary"]
    wave = "#d97757" if m == "nordic" else p["primary"]
    return (
        f'<g filter="url(#ds)">'
        f'<path d="M40 176C40 127 79 88 128 88C177 88 216 127 216 176" fill="none" stroke="{track}" stroke-opacity="{"0.35" if m == "mono" else "0.95"}" stroke-width="22"/>'
        f'<path d="M40 176C40 127 79 88 128 88C156 88 182 102 198 123" fill="none" stroke="{arc}" stroke-width="22"/>'
        f'<path d="M48 192H88L108 132L136 208L160 156L176 192H212" fill="none" stroke="{wave}" stroke-width="13"/>'
        f'<circle cx="212" cy="192" r="11" fill="{p["rose"]}"/>'
        f"</g>"
    )


def art_music(p):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M64 62L180 128L64 194V62Z" fill="{p["rose"]}" fill-opacity="0.18" stroke="{p["ink"]}" stroke-width="11"/>'
            f'<path d="M204 88C218 110 218 146 204 168" fill="none" stroke="{p["rose"]}" stroke-width="11"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M60 64L188 128L60 192V64Z" fill="#0b1220" fill-opacity="0.86" stroke="{p["rose"]}" stroke-width="11"/>'
            f'<path d="M88 96L152 128L88 160V96Z" fill="{p["rose"]}"/>'
            f'<path d="M204 88C218 110 218 146 204 168" fill="none" stroke="{p["primary"]}" stroke-width="11"/>'
            f"</g>"
        )
    fill = "#d97757" if m == "nordic" else "url(#g_rose)"
    return (
        f'<g filter="url(#ds)">'
        f'<path d="M60 66C60 54 74 46 84 52L184 114C194 120 194 136 184 142L84 204C74 210 60 202 60 190V66Z" fill="{fill}"/>'
        f'<path d="M88 90L156 128L88 166V90Z" fill="#ffffff" fill-opacity="{"0.9" if m == "nordic" else "0.28"}"/>'
        f'<path d="M204 92C218 112 218 144 204 164" fill="none" stroke="{p["rose"]}" stroke-width="11"/>'
        f"</g>"
    )


def art_mail(p):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<rect x="32" y="64" width="192" height="128" rx="22" fill="{p["primary"]}" fill-opacity="0.12" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<path d="M40 76L128 140L216 76" fill="none" stroke="{p["primary"]}" stroke-width="10"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<rect x="28" y="64" width="200" height="136" rx="24" fill="#0b1220" fill-opacity="0.86" stroke="{p["primary"]}" stroke-width="10"/>'
            f'<path d="M36 76L128 144L220 76" fill="none" stroke="{p["rose"]}" stroke-width="11"/>'
            f"</g>"
        )
    if m == "nordic":
        return (
            f'<g filter="url(#ds)">'
            f'<rect x="28" y="64" width="200" height="136" rx="20" fill="#e7e2d8"/>'
            f'<path d="M28 80L128 144L228 80V180C228 191 219 200 208 200H48C37 200 28 191 28 180V80Z" fill="#d4cbbf"/>'
            f'<path d="M36 72L128 136L220 72" fill="#d97757"/>'
            f"</g>"
        )
    return (
        f'<g filter="url(#ds)">'
        f'<rect x="28" y="64" width="200" height="136" rx="24" fill="#0284c7"/>'
        f'<path d="M40 72L128 136L216 72" fill="#7dd3fc" fill-opacity="0.92"/>'
        f'<path d="M28 88L128 152L228 88V176C228 189 217 200 204 200H52C39 200 28 189 28 176V88Z" fill="#38bdf8" fill-opacity="0.88"/>'
        f'<path d="M40 76L128 140L216 76" fill="none" stroke="#ffffff" stroke-opacity="0.72" stroke-width="8"/>'
        f"</g>"
    )


def art_photos(p):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<rect x="32" y="52" width="192" height="152" rx="24" fill="none" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<circle cx="172" cy="96" r="18" fill="none" stroke="{p["warm"]}" stroke-width="9"/>'
            f'<path d="M40 188L100 120L148 172L176 144L216 188" fill="none" stroke="{p["emerald"]}" stroke-width="10"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<rect x="32" y="52" width="192" height="152" rx="26" fill="#0b1220" fill-opacity="0.86" stroke="{p["accent"]}" stroke-width="10"/>'
            f'<circle cx="176" cy="96" r="20" fill="{p["warm"]}"/>'
            f'<path d="M40 188L100 116L152 172L180 140L216 188" fill="none" stroke="{p["emerald"]}" stroke-width="11"/>'
            f"</g>"
        )
    sky = "#dce6f0" if m == "nordic" else "#0ea5e9"
    sky_op = "1" if m == "nordic" else "0.34"
    m1 = "#6b9e78" if m == "nordic" else "#10b981"
    m2 = "#4c7a59" if m == "nordic" else "#34d399"
    return (
        f'<g filter="url(#ds)">'
        f'<rect x="32" y="52" width="192" height="152" rx="26" fill="{sky}" fill-opacity="{sky_op}" stroke="#7dd3fc" stroke-opacity="{"0" if m == "nordic" else "0.65"}" stroke-width="8"/>'
        f'<circle cx="176" cy="96" r="22" fill="{p["warm"]}"/>'
        f'<path d="M36 188L100 112L152 172L180 140L220 188C220 195 214 200 206 200H50C42 200 36 195 36 188Z" fill="{m1}"/>'
        f'<path d="M36 188L100 112L136 200H50C42 200 36 195 36 188Z" fill="{m2}"/>'
        f"</g>"
    )


def art_trash(p, full=False):
    m = p["mode"]
    if m == "mono":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M52 68H204M96 68V48C96 41 101 36 108 36H148C155 36 160 41 160 48V68" fill="none" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<path d="M68 68L80 204C81 213 88 220 97 220H159C168 220 175 213 176 204L188 68" fill="{p["ink"]}" fill-opacity="0.08" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<path d="M104 104L108 184M128 104V184M152 104L148 184" stroke="{p["ink"]}" stroke-opacity="0.55" stroke-width="9"/>'
            f"</g>"
        )
    if m == "neon":
        return (
            f'<g filter="url(#ds)">'
            f'<path d="M52 68H204M96 68V48C96 41 101 36 108 36H148C155 36 160 41 160 48V68" fill="none" stroke="#94a3b8" stroke-width="10"/>'
            f'<path d="M68 68L80 204C81 213 88 220 97 220H159C168 220 175 213 176 204L188 68" fill="#0b1220" fill-opacity="0.86" stroke="#94a3b8" stroke-width="10"/>'
            f'<path d="M104 104L108 184M128 104V184M152 104L148 184" stroke="{p["primary"]}" stroke-width="9"/>'
            f"</g>"
        )
    body = "#d4cbbf" if m == "nordic" else "#94a3b8"
    body_op = "1" if m == "nordic" else "0.58"
    lid = "#b5afa6" if m == "nordic" else "#cbd5e1"
    flute = "#8c857b" if m == "nordic" else "#e2e8f0"
    o = '<g filter="url(#ds)">'
    if full:
        o += '<path d="M84 64L108 40L148 48L172 68Z" fill="#f8fafc" fill-opacity="0.88"/>'
    o += (
        f'<path d="M96 48C96 41 101 36 108 36H148C155 36 160 41 160 48V60H96V48Z" fill="#94a3b8"/>'
        f'<rect x="52" y="60" width="152" height="18" rx="9" fill="{lid}"/>'
        f'<path d="M64 84H192L179 204C178 213 170 220 161 220H95C86 220 78 213 77 204L64 84Z" '
        f'fill="{body}" fill-opacity="{body_op}" stroke="{lid}" stroke-opacity="0.72" stroke-width="7"/>'
        f'<path d="M100 112L104 188M128 112V188M156 112L152 188" stroke="{flute}" stroke-opacity="0.82" stroke-width="9"/>'
        f"</g>"
    )
    return o


def art_document(p, raw_glyph="", accent=None):
    m = p["mode"]
    ac = accent or p["warm"]
    if m == "mono":
        o = (
            f'<g filter="url(#ds)">'
            f'<path d="M60 36H156L208 88V204C208 213 201 220 192 220H60C51 220 44 213 44 204V52C44 43 51 36 60 36Z" '
            f'fill="{p["ink"]}" fill-opacity="0.06" stroke="{p["ink"]}" stroke-width="10"/>'
            f'<path d="M156 36V88H208" fill="none" stroke="{p["ink"]}" stroke-opacity="0.5" stroke-width="9"/>'
        )
        if raw_glyph:
            g = raw_glyph.replace("currentColor", ac)
            o += f'<g transform="translate(80 108) scale(4.0)">{g}</g>'
        else:
            o += f'<path d="M80 116H168M80 152H152M80 184H120" stroke="{ac}" stroke-width="10"/>'
        return o + "</g>"

    if m == "neon":
        o = (
            f'<g filter="url(#ds)">'
            f'<path d="M60 36H156L208 88V204C208 213 201 220 192 220H60C51 220 44 213 44 204V52C44 43 51 36 60 36Z" '
            f'fill="#0b1220" fill-opacity="0.86" stroke="{ac}" stroke-width="10"/>'
            f'<path d="M156 36V88H208" fill="none" stroke="{ac}" stroke-opacity="0.6" stroke-width="8"/>'
        )
        if raw_glyph:
            g = raw_glyph.replace("currentColor", p["primary"])
            o += f'<g transform="translate(80 108) scale(4.0)">{g}</g>'
        else:
            o += f'<path d="M80 108H140M80 144H172M80 180H144" stroke="{p["primary"]}" stroke-width="11"/>'
        return o + "</g>"

    fold = "#d4cbbf" if m == "nordic" else "#cbd5e1"
    o = (
        f'<g filter="url(#ds)">'
        f'<path d="M60 36C51 36 44 43 44 52V204C44 213 51 220 60 220H196C205 220 212 213 212 204V88L160 36H60Z" fill="url(#g_paper)"/>'
        f'<path d="M160 36V72C160 81 167 88 176 88H212L160 36Z" fill="{fold}"/>'
        f'<rect x="76" y="76" width="56" height="14" rx="7" fill="{ac}"/>'
    )
    if raw_glyph:
        g = raw_glyph.replace("currentColor", "#334155")
        o += f'<g transform="translate(80 112) scale(4.0)" opacity="0.85">{g}</g>'
    else:
        o += (
            '<rect x="76" y="120" width="104" height="12" rx="6" fill="#94a3b8"/>'
            '<rect x="76" y="152" width="88" height="12" rx="6" fill="#94a3b8"/>'
            '<rect x="76" y="184" width="64" height="12" rx="6" fill="#cbd5e1"/>'
        )
    return o + "</g>"


def art_freeform_glyph(p, raw_glyph, accent):
    """Universal freeform icon renderer (zero squircle!) for all remaining catalog icons.

    Renders the icon's own crisp vector silhouette floating freely with a subtle
    translucent glass/paper/neon fill and clean directional shading.
    """
    m = p["mode"]
    if m == "mono":
        g = raw_glyph.replace("currentColor", p["ink"])
        return (
            f'<g filter="url(#ds)">'
            f'<g transform="translate(36 36) scale(7.6667)">{g}</g>'
            f'<circle cx="198" cy="198" r="14" fill="{accent}" fill-opacity="0.85"/>'
            f"</g>"
        )
    if m == "neon":
        g_core = raw_glyph.replace("currentColor", "#0b1220")
        g_rim = raw_glyph.replace("currentColor", accent)
        return (
            f'<g filter="url(#ds)">'
            f'<g transform="translate(34 38) scale(7.8333)" opacity="0.82">{g_core}</g>'
            f'<g transform="translate(34 34) scale(7.8333)">{g_rim}</g>'
            f"</g>"
        )
    # Glacier Glass & Nordic Paper: pure freeform silhouette with gradient fill + subtle top highlight
    g_fill = raw_glyph.replace("currentColor", "url(#g_ac)")
    g_hi = raw_glyph.replace("currentColor", "#ffffff")
    return (
        f'<g filter="url(#ds)">'
        f'<g transform="translate(34 34) scale(7.8333)">{g_fill}</g>'
        f'<g transform="translate(34 31) scale(7.8333)" opacity="{"0.24" if m == "glass" else "0.14"}">{g_hi}</g>'
        f"</g>"
    )


HERO_APPS = {
    "start-here-kde-plasma": art_launcher,
    "org.kde.plasma.kickoff": art_launcher,
    "tanux-logo": art_launcher,
    "agy-flow": art_launcher,
    "agy-flow-mono": art_launcher,
    "agy-flow-nordic": art_launcher,
    "agy-flow-neon": art_launcher,
    "system-file-manager": lambda p: art_folder(p, "folder"),
    "dolphin": lambda p: art_folder(p, "folder"),
    "org.kde.dolphin": lambda p: art_folder(p, "folder"),
    "utilities-terminal": lambda p: art_terminal(p, ">_"),
    "konsole": lambda p: art_terminal(p, ">_"),
    "org.kde.konsole": lambda p: art_terminal(p, ">_"),
    "Alacritty": lambda p: art_terminal(p, "A"),
    "alacritty": lambda p: art_terminal(p, "A"),
    "wezterm": lambda p: art_terminal(p, "W"),
    "internet-web-browser": lambda p: art_browser(p, "globe"),
    "firefox": lambda p: art_browser(p, "firefox"),
    "google-chrome": lambda p: art_browser(p, "chrome"),
    "chromium": lambda p: art_browser(p, "chromium"),
    "accessories-text-editor": art_code,
    "kate": art_code,
    "vscode": art_code,
    "code": art_code,
    "preferences-system": art_settings,
    "systemsettings": art_settings,
    "plasmadiscover": art_discover,
    "system-software-install": art_discover,
    "utilities-system-monitor": art_monitor,
    "multimedia-audio-player": art_music,
    "multimedia-player": art_music,
    "elisa": art_music,
    "vlc": art_music,
    "internet-mail": art_mail,
    "thunderbird": art_mail,
    "gwenview": art_photos,
    "koko": art_photos,
    "preferences-desktop-wallpaper": art_photos,
    "knotes": lambda p: art_document(p, "", p["warm"]),
}


def render_scalable(variant: str, cat: str, name: str) -> str:
    p = THEMES[variant]
    accent = ip.hue(name, cat)
    if p["mode"] == "nordic":
        # Soften saturated hues into warm Scandinavian matte tones
        accent = mix(accent, "#c8b8a4", 0.34)
    elif p["mode"] == "neon":
        accent = mix(accent, "#22d3ee", 0.25)

    if cat == "places" and (name == "user-home" or name.startswith("folder")):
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
        return document(name, art_folder(p, name, badge), p, accent)

    if cat == "places" and name == "user-trash":
        return document(name, art_trash(p, full=False), p, accent)
    if cat == "places" and name == "user-trash-full":
        return document(name, art_trash(p, full=True), p, accent)
    if cat == "apps" and name in HERO_APPS:
        return document(name, HERO_APPS[name](p), p, accent)

    raw = ip.glyph(cat, name)
    if cat == "mimetypes":
        return document(name, art_document(p, raw, accent), p, accent)
    return document(name, art_freeform_glyph(p, raw, accent), p, accent)
