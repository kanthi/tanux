"""Validate and package all four variants for extraction into XDG_DATA_HOME."""

import json
import re
import tarfile
from configparser import ConfigParser
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from variants import VARIANTS

from build import layout

root = Path(__file__).resolve().parents[2]
archive = root / "build/cx-splash-kde.tar.gz"


def check_neutral(text, path):
    # Independently check literal paints, including CSS and short hex forms.
    for match in re.finditer(r"(?<!url[(])#([a-fA-F0-9]{6}|[a-fA-F0-9]{3})\b", text):
        value = match[1]
        step = len(value) // 3
        assert len({value[i : i + step] for i in range(0, len(value), step)}) == 1, path


def check_distinct(files):
    seen = {}
    for path in files:
        # Compare the drawing itself, excluding descriptive titles.
        data = re.sub(r"<title>.*?</title>", "", path.read_text())
        assert data not in seen, (path, seen.get(data))
        seen[data] = path


def check(data, variant, required, extra):
    mode = variant.mode.lower()
    suffix = "-dark" if mode == "dark" else ""
    icon = variant.icon
    theme = variant.theme
    plugin = "org.tanux." + theme
    scheme = variant.scheme
    package = data / "plasma/look-and-feel" / plugin
    style = data / "plasma/desktoptheme" / theme
    dest = data / "icons" / icon
    paths = {f.relative_to(dest) for f in dest.rglob("*.svg")}
    for path, target in extra.items():
        assert path.with_name(target) in paths
    paths.update(extra)
    if required is None:
        base = root / "assets/icons" / ("cx-simple" + suffix)
        assert (base / "index.theme").is_file(), base
        required = {f.relative_to(base) for f in base.rglob("*.svg")}
    missing = required - paths
    assert not missing, missing
    assert (style / "colors").read_bytes() == (
        data / f"color-schemes/{scheme}.colors"
    ).read_bytes()
    if variant.mono:
        for triple in re.findall(r"=(\d+,\d+,\d+)", (style / "colors").read_text()):
            assert len(set(triple.split(","))) == 1, triple
        qml = (package / "contents/splash/Splash.qml").read_text()
        check_neutral(qml, package)
    for directory in (style, package):
        assert (
            json.loads((directory / "metadata.json").read_text())["KPlugin"]["Id"]
            == directory.name
        )
    defaults = (package / "contents/defaults").read_text().splitlines()
    for entry in [
        f"Theme={icon}",
        f"name={theme}",
        f"ColorScheme={scheme}",
        f"Theme={plugin}",
    ]:
        assert entry in defaults, entry
    assert (package / "contents/splash/images/grid.svg").read_bytes() == (
        dest / f"scalable/apps/{variant.launcher}.svg"
    ).read_bytes()
    assert (
        package / "contents/layouts/org.kde.plasma.desktop-layout.js"
    ).read_bytes() == layout(variant).encode()
    idx = ConfigParser()
    idx.read(dest / "index.theme")
    assert idx["Icon Theme"]["Name"] == variant.title
    if variant.dark:
        assert "breeze-dark" in idx["Icon Theme"].get("Inherits", "").split(",")
    dirs = idx["Icon Theme"]["Directories"].split(",")
    assert all(k in idx and (dest / k).is_dir() for k in dirs)
    assert all(str(f.parent) in dirs for f in paths)
    for category in ["places", "mimetypes", "devices", "categories"]:
        check_distinct(
            f
            for f in (dest / "scalable" / category).glob("*.svg")
            if not f.is_symlink()
        )
    for names in [
        ["org.kde.ark", "org.kde.discover"],
        ["org.kde.kate", "org.kde.marknote"],
        ["camera-photo", "org.kde.spectacle", "org.kde.koko", "org.kde.gwenview"],
        ["org.kde.elisa", "org.kde.isoimagewriter"],
    ]:
        check_distinct(dest / "scalable/apps" / (name + ".svg") for name in names)
    for directory in (dest, style, package):
        for f in directory.rglob("*.svg"):
            assert f.resolve(strict=True).is_relative_to(directory.resolve()), f
            if f.is_symlink():
                continue
            if variant.mono:
                check_neutral(f.read_text(), f)
            svg = ET.parse(f).getroot()
            assert svg.tag.endswith("}svg"), f
            assert not any(x.tag.endswith(("}image", "}script")) for x in svg.iter()), f
            ids = [x.attrib["id"] for x in svg.iter() if "id" in x.attrib]
            assert len(ids) == len(set(ids)), f
            assert set(re.findall(r"url\(#([^)]+)\)", f.read_text())) <= set(ids), f
    print(
        variant.title,
        len(paths),
        "SVG paths including",
        sum(f in extra or (dest / f).is_symlink() for f in paths),
        "aliases",
    )
    return paths


def linux_aliases(out, icon):
    # Case-insensitive volumes cannot store both variants. Add the missing
    # links directly to the tar and verify them separately from extraction.
    directory = Path("icons") / icon
    names = {m.name for m in out.getmembers()}
    extra = {}
    for size in ("16x16", "22x22", "scalable"):
        for suffix in (".svg", "-symbolic.svg"):
            for alias, master in [
                ("alacritty", "Alacritty"),
                ("org.gnome.clocks", "clock"),
                ("org.gnome.Clocks", "clock"),
            ]:
                path = Path(size, "apps", alias + suffix)
                if str(directory / path) in names:
                    continue
                member = tarfile.TarInfo(str(directory / path))
                member.type = tarfile.SYMTYPE
                member.linkname = master + suffix
                member.mode = 0o777
                out.addfile(member)
                extra[member.name] = member.linkname
    return extra


def pack(variants, archive, required=None):
    archive.parent.mkdir(exist_ok=True)
    extra = {}
    with tarfile.open(archive, "w:gz") as out:
        for variant in variants:
            theme = variant.theme
            for name in [
                "icons/" + variant.icon,
                "plasma/desktoptheme/" + theme,
                "plasma/look-and-feel/org.tanux." + theme,
            ]:
                out.add(
                    root / "assets" / name,
                    arcname=name,
                    filter=lambda t: None if Path(t.name).name.startswith(".") else t,
                )
            if variant.collection == "Frost":
                extra.update(linux_aliases(out, variant.icon))
            out.add(
                root / "assets/plasma/desktoptheme" / theme / "colors",
                arcname=f"color-schemes/{variant.scheme}.colors",
            )
    with TemporaryDirectory() as tmp, tarfile.open(archive) as inp:
        for name, target in extra.items():
            alias = inp.getmember(name)
            assert alias.issym() and alias.linkname == target
        inp.extractall(
            tmp, members=[m for m in inp if m.name not in extra], filter="data"
        )
        paths = []
        for v in variants:
            directory = Path("icons", v.icon)
            links = {
                Path(k).relative_to(directory): t
                for k, t in extra.items()
                if Path(k).is_relative_to(directory)
            }
            paths.append(check(Path(tmp), v, required, links))
        assert all(p == paths[0] for p in paths)
    print(archive)


if __name__ == "__main__":
    pack(VARIANTS, archive)
