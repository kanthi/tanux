"""Validate Flow independently of older, partially migrated icon sets."""
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import icon_parity as parity

assets = parity.ROOT.parent
theme = parity.ROOT / "cx-flow"
plasma = assets / "plasma"
required = parity.linux_names(parity.paths(parity.ROOT / "cx-b2f-dark"))
masters = parity.verify(theme, required)
files = parity.paths(theme)
print(f"{masters} SVGs, {len(files)-masters} links, {len(required)} Linux names")
for key, item in files.items():
    if not item.resolve(strict=True).is_relative_to(theme):
        raise ValueError(key)

for name in ["cx-flow", "cx-flow-liquid", "cx-flow-solid"]:
    style = plasma / "desktoptheme" / name
    package = plasma / "look-and-feel" / ("org.tanux." + name)
    for part in (style, package):
        assert json.loads((part / "metadata.json").read_text())["KPlugin"]["Id"] == part.name
        for svg in part.rglob("*.svg"):
            parity.check_svg(svg.read_text())
    content = package / "contents"
    defaults = (content / "defaults").read_text().splitlines()
    assert {"Theme=cx-flow", "name=" + name, "ColorScheme=CXFlow", "Theme=" + package.name} <= set(defaults)
    layout = content / "layouts/org.kde.plasma.desktop-layout.js"
    subprocess.run(["node", "--check", layout], check=True)
    script = layout.read_text()
    pins = re.findall(r'applications:(.+?)\.desktop"', script)
    assert len(pins) == len(set(pins)) == 9
    for icon in pins:
        key = "tanux-logo" if icon == "org.tanux.launcher" else icon
        assert f"scalable/apps/{key}.svg" in files, key
    for applet in re.findall(r'addWidget\("(org\.tan(?:ix|ux)\.[\w.]+)"\)', script):
        directory = plasma / "plasmoids" / applet
        assert (directory / "contents/ui/main.qml").is_file()
        assert json.loads((directory / "metadata.json").read_text())["KPlugin"]["Id"] == applet
    print(name, "OK")

# Emit the two alternative capitalizations directly into tar on case-insensitive hosts.
def add_icons(archive, prefix):
    archive.add(theme, arcname=prefix)
    lookup = {key.lower(): key for key in files}
    for key in sorted(required - files.keys()):
        link = tarfile.TarInfo(prefix + "/" + key)
        link.type = tarfile.SYMTYPE
        link.mode = 0o777
        link.linkname = os.path.basename(lookup[key.lower()])
        archive.addfile(link)

if "--pack" in sys.argv:
    out = assets.parent / "build/cx-flow"
    out.mkdir(parents=True, exist_ok=True)
    with tarfile.open(out / "cx-flow-icons.tar.gz", "w:gz") as archive:
        add_icons(archive, "cx-flow")
    wallpaper = out / "tanux-flow.png"
    source = assets / "wallpapers/tanux-flow.svg"
    if shutil.which("rsvg-convert"):
        subprocess.run(["rsvg-convert", source, "-o", wallpaper], check=True)
    else:
        subprocess.run(["node", "-e", """
            const fs = require("node:fs")
            const {Resvg} = require("@resvg/resvg-js")
            fs.writeFileSync(process.argv[2], new Resvg(fs.readFileSync(process.argv[1])).render().asPng())
        """, source, wallpaper], check=True)
    with tarfile.open(out / "cx-flow-kde.tar.gz", "w:gz") as archive:
        add_icons(archive, "icons/cx-flow")
        archive.add(wallpaper, "backgrounds/tanux/tanux-flow.png")
        archive.add(assets / "layouts/org.tanux.launcher.desktop", "applications/org.tanux.launcher.desktop")
        archive.add(plasma / "desktoptheme/cx-flow/colors", "color-schemes/CXFlow.colors")
        for pattern in ("desktoptheme/cx-flow*", "look-and-feel/org.tanux.cx-flow*",
                        "plasmoids/org.tanux.flow*", "plasmoids/org.tanix.activeapp", "plasmoids/org.tanix.spotlight"):
            for folder in sorted(plasma.glob(pattern)):
                archive.add(folder, folder.relative_to(assets))
