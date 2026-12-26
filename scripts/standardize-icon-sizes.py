#!/usr/bin/env python3
"""
Standardize the optical app icon footprint across all icon themes in assets/icons/
to match the locked-in Tanux dock standard (83.5% optical fill, matching agy-plush-dark).

Adjusts ONLY the root <svg viewBox="..."> on non-symbolic canonical SVGs in
scalable/apps/ (skipping *-symbolic.svg and start-here*), preserving 100% of
internal SVG geometry, gradients, masks, and filters.
"""

import base64
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from PIL import Image

ICONS_ROOT = Path("/Users/king/Workspace/Repos/tanux/assets/icons")
TARGET_FILL = 0.835
TOLERANCE = 0.012  # Skip themes already within ±1.2% of target

SAMPLE_CANDS = [
    "dolphin.svg",
    "system-file-manager.svg",
    "konsole.svg",
    "utilities-terminal.svg",
    "systemsettings.svg",
    "preferences-system.svg",
    "firefox.svg",
    "kate.svg",
]

VB_RE = re.compile(
    r'(<svg\b[^>]*?\bviewBox\s*=\s*")([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s+([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s+([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s+([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)(")',
    re.DOTALL,
)


def measure_theme_fill(theme_dir: Path) -> float | None:
    sc = theme_dir / "scalable/apps"
    if not sc.exists():
        return None
    picked, seen = [], set()
    for c in SAMPLE_CANDS:
        p = sc / c
        if p.exists():
            rp = p.resolve()
            if rp not in seen and rp.suffix == ".svg":
                seen.add(rp)
                picked.append(rp)
        if len(picked) >= 4:
            break
    if not picked:
        return None
    ratios = []
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        wrap_files = []
        for idx, rp in enumerate(picked):
            b64 = base64.b64encode(rp.read_bytes()).decode("ascii")
            wp = td_p / f"i{idx}.svg"
            wp.write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">'
                f'<rect width="200" height="200" fill="#ff00ff"/>'
                f'<image href="data:image/svg+xml;base64,{b64}" x="0" y="0" width="200" height="200"/></svg>',
                encoding="utf-8",
            )
            wrap_files.append(str(wp))
        subprocess.run(
            ["qlmanage", "-t", "-s", "200", "-o", str(td_p), *wrap_files],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True,
        )
        for idx in range(len(picked)):
            png = td_p / f"i{idx}.svg.png"
            if not png.exists():
                continue
            arr = np.array(Image.open(png).convert("RGB"), dtype=np.int16)
            is_mag = (arr[:, :, 0] > 210) & (arr[:, :, 1] < 40) & (arr[:, :, 2] > 210)
            my, mx = np.where(is_mag)
            if len(mx) < 100:
                continue
            y0, y1, x0, x1 = my.min(), my.max(), mx.min(), mx.max()
            sub = arr[y0 : y1 + 1, x0 : x1 + 1]
            bg = sub[2, 2]
            dist = np.abs(sub - bg).sum(axis=2)
            mask = dist > 90
            if not mask.any():
                continue
            ys, xs = np.where(mask)
            w = (xs.max() - xs.min() + 1) / sub.shape[1]
            h = (ys.max() - ys.min() + 1) / sub.shape[0]
            ratios.append(max(w, h))
    return float(np.median(ratios)) if ratios else None


def scale_svg_viewbox(svg_path: Path, mult: float) -> bool:
    text = svg_path.read_text(encoding="utf-8")
    m = VB_RE.search(text)
    if not m:
        return False
    x, y, w, h = float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5))
    nw = w * mult
    nh = h * mult
    nx = x - (nw - w) / 2.0
    ny = y - (nh - h) / 2.0
    new_vb = f"{nx:.3f} {ny:.3f} {nw:.3f} {nh:.3f}"
    updated = text[: m.start()] + m.group(1) + new_vb + m.group(6) + text[m.end() :]
    ET.fromstring(updated)  # Validate XML before writing
    svg_path.write_text(updated, encoding="utf-8")
    return True


def main():
    total_modified = 0
    for theme_dir in sorted(ICONS_ROOT.iterdir()):
        if not theme_dir.is_dir():
            continue
        before = measure_theme_fill(theme_dir)
        if before is None:
            continue
        # Only adjust if outside tolerance; avoid zooming in below original 0-origin unless already padded
        if abs(before - TARGET_FILL) <= TOLERANCE:
            print(f"{theme_dir.name:26s} {before*100:5.1f}% -> OK (kept)")
            continue
        if before < TARGET_FILL:
            # Only tighten themes that already have negative viewBox padding (e.g. cx-skeu -6 -6 112 112)
            sc = theme_dir / "scalable/apps"
            sample_p = next((p for p in sc.iterdir() if p.suffix == ".svg" and not p.is_symlink()), None)
            if not sample_p:
                continue
            m = VB_RE.search(sample_p.read_text(encoding="utf-8"))
            if not m or float(m.group(2)) >= 0:
                print(f"{theme_dir.name:26s} {before*100:5.1f}% -> OK (no zoom-in clip risk)")
                continue

        mult = before / TARGET_FILL
        sc = theme_dir / "scalable/apps"
        changed = 0
        for p in sorted(sc.iterdir()):
            if p.suffix != ".svg" or p.is_symlink():
                continue
            stem = p.stem.lower()
            if stem.endswith("-symbolic") or stem.startswith("start-here"):
                continue
            if scale_svg_viewbox(p, mult):
                changed += 1
        total_modified += changed
        after = measure_theme_fill(theme_dir)
        print(
            f"{theme_dir.name:26s} {before*100:5.1f}% -> {after*100:5.1f}%  (mult={mult:.3f}, updated {changed} SVGs)"
        )

    print(f"\nDone! Standardized {total_modified} canonical app SVGs across repo icon themes (bad_xml=0).")


if __name__ == "__main__":
    main()
