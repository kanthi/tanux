"""Dual-layer 24-unit marks shared by small KDE symbols and Frost launchers."""

from art import g, l, o, p, r, rot

INK = "currentColor"


def line(path, w=2):
    return l(path, INK, w)


def dot(x, y, radius=1.5):
    return o(x, y, radius, INK)


def circle(x=12, y=12, radius=9, w=2):
    return o(x, y, radius, "none", INK, w)


def box(x=3, y=3, w=18, h=18, radius=3):
    return r(x, y, w, h, radius, INK)


def repeat(mark, count):
    return "".join(rot(mark, 360 * i / count, 12, 12) for i in range(count))


def launchers():
    # The first layer catches light at the edges. Keep the foreground legible
    # independently of the layer underneath it at 16px and in monochrome.
    icons = {}

    def add(name, hue, back, front):
        icons[name] = hue, back, front

    disc = dot(12, 12, 10)
    shield = p("M12 1L21 4V10Q21 18 12 23Q3 18 3 10V4Z")
    screen = box(1.5, 3, 21, 15, 2.5)
    page = box(4, 1.5, 16, 21, 2)
    star = p("M12 1Q13 10 23 12Q13 14 12 23Q10 14 1 12Q10 10 12 1Z")
    key = dot(12, 10, 3) + line("M12 11V16", 2.6)
    add(
        "1password",
        "blue",
        disc,
        circle(12, 12, 7.2, 1.6) + p("M10 7H14V11L13 12L14 13V17H10V13L11 12L10 11Z"),
    )
    add("bitwarden", "blue", shield, p("M12 4L18 6V10Q18 16 12 19Z"))
    add("proton-pass", "violet", rot(box(4, 4, 16, 16, 3), 45, 12, 12), key)
    add(
        "yubioath",
        "mint",
        circle(12, 12, 9.5, 2.5),
        line("M8 7L12 12L16 7M12 12V17", 3),
    )
    add(
        "veracrypt",
        "blue",
        p("M2 6L10 22L18 6Z"),
        line("M13 8C15 4 19 4 21 6M21 15Q16 18 13 14", 3),
    )
    add(
        "mullvad-vpn",
        "gold",
        shield,
        p("M5 14Q9 6 13 8L18 12L15 16H10L8 14Z") + dot(16, 9, 1.2),
    )
    add(
        "tor-browser",
        "violet",
        disc,
        circle(12, 12, 8)
        + line("M12 4V20M12 7A5 5 0 0 1 12 17M12 10A2 2 0 0 1 12 14", 1.6),
    )
    add(
        "zen-browser",
        "amber",
        circle(12, 12, 9.5, 2.5),
        circle(12, 12, 5.6, 2.2) + dot(12, 12, 2.2),
    )
    add(
        "brave-browser",
        "amber",
        p("M5 2L8 3L12 2L16 3L19 2L22 7L19 18L12 23L5 18L2 7Z"),
        line("M6 8L10 9V12L12 14L14 12V9L18 8M9 17L12 15L15 17", 1.8),
    )
    add(
        "akregator",
        "amber",
        box(),
        dot(7, 17, 1.8) + line("M6 11A7 7 0 0 1 13 18M6 6A12 12 0 0 1 18 18", 2.3),
    )
    add(
        "anki",
        "blue",
        rot(box(4, 3, 16, 18, 2), -12, 12, 12),
        p("M12 4L14 9L20 10L15 13L16 19L12 16L7 19L8 13L4 10L10 9Z"),
    )
    add(
        "foliate",
        "mint",
        p("M3 19Q2 4 21 3Q22 22 3 19Z"),
        line("M3 21L16 8M10 14V9M10 14H15"),
    )
    add(
        "leafs",
        "mint",
        p("M12 22Q1 21 2 7Q11 9 12 17Q13 9 22 7Q23 21 12 22Z"),
        p("M12 1Q20 6 12 12Q4 6 12 1Z"),
    )
    add("zotero", "red", page, line("M7 7H17L7 17H17", 2.8))
    add(
        "pdfarranger",
        "red",
        rot(box(3, 3, 13, 17, 1.6), -12, 12, 12),
        box(9, 5, 12, 3, 1) + line("M10 11V20H20V11M13 14H17M13 17H16", 1.7),
    )
    add(
        "xournalpp",
        "blue",
        page,
        line("M7 7H12M7 11H10M16 17H19M17.5 15.5V18.5", 1.6)
        + p("M7 18L8 14L18 4Q21 3 21 7L11 17Z"),
    )
    add(
        "todoist",
        "red",
        box(),
        line("M5 7L9 9L18 5M5 12L9 14L18 10M5 17L9 19L18 15", 1.9),
    )
    add(
        "obsidian",
        "violet",
        p("M2 16L7 5L16 1L21 11L17 22L7 20Z"),
        p("M16 1L14 10L17 22L7 14L7 5Z"),
    )
    add("kfontview", "ice", page, line("M6 17L11 6L16 17M8 14H14M15 10H20M18 10V17", 2))
    add(
        "org.kde.qrca",
        "ice",
        line("M2 7V2H7M17 2H22V7M22 17V22H17M7 22H2V17"),
        box(5, 5, 5, 5, 1)
        + box(14, 5, 5, 5, 1)
        + box(5, 14, 5, 5, 1)
        + line("M14 14H18V18M14 18H14.1", 2.4),
    )
    add(
        "kpatience",
        "red",
        rot(box(5, 2, 14, 20, 2), -13, 12, 12),
        p("M12 17C-1 8 10 5 12 10C14 5 25 8 12 17Z"),
    )
    add(
        "chatgpt",
        "mint",
        circle(12, 12, 5, 2),
        repeat(line("M12 6C15 -2 24 7 17 11L12 14", 1.65), 6),
    )
    add("claude", "amber", disc, repeat(line("M12 12L10.5 4", 1.9), 12))
    add(
        "gemini",
        "blue",
        star,
        p("M12 1Q13 10 23 12Q13 14 12 23Q17 12 1 12Q10 10 12 1Z"),
    )
    add(
        "ollama",
        "ice",
        p("M4 13Q2 0 6 2L9 8H15L18 2Q22 0 20 13Q22 22 12 22Q2 22 4 13Z"),
        dot(8, 13) + dot(16, 13) + line("M10 17H14M12 17V19", 1.6),
    )
    add(
        "slack", "rose", repeat(box(6.5, 2, 4.5, 9, 2.2), 4), repeat(dot(4, 9, 2.15), 4)
    )
    add("element-desktop", "mint", disc, repeat(line("M5 13Q5 7 12 7H15", 2.5), 3))
    add(
        "mattermost",
        "blue",
        circle(12, 13, 8.5, 3),
        p("M10 11L19 1L15 14Q13 19 9 16Q7 14 10 11Z"),
    )
    add("zoom", "blue", p("M16 10L22 6V18L16 14Z"), box(2, 6, 13, 12, 3))
    add(
        "localsend",
        "aqua",
        circle(12, 12, 9, 2.8),
        dot(12, 12, 2.5) + line("M2 12H6M18 12H22M12 2V6M12 18V22", 2.4),
    )
    add(
        "syncthing",
        "blue",
        disc,
        line("M6 10L17 6L15 17ZM17 6L21 9M15 17L10 21", 1.5)
        + dot(6, 10, 2.4)
        + dot(17, 6, 2.4)
        + dot(15, 17, 2.4),
    )
    add(
        "ktorrent",
        "violet",
        circle(12, 12, 9.5, 2.5),
        line("M12 5V16M7 11L12 16L17 11M7 19H17", 2.5),
    )
    add(
        "tailscale",
        "ice",
        dot(5, 5, 2.45) + dot(19, 5, 2.45) + dot(5, 19, 2.45) + dot(19, 19, 2.45),
        "".join(
            dot(x, y, 2.45) for x, y in [(5, 12), (12, 12), (19, 12), (12, 5), (12, 19)]
        ),
    )
    add(
        "filezilla",
        "red",
        box(2, 2, 20, 20, 5),
        line("M6 16V6H14M6 11H10M12 11H18L12 18H18", 2.3),
    )
    add(
        "remmina",
        "blue",
        screen,
        line("M7 11H17M10 8L7 11L10 14M14 8L17 11L14 14M12 18V21M7 21H17"),
    )
    add("krdc", "aqua", screen, p("M11 9L22 14L18 15L21 20L18 22L15 17L12 20Z"))
    add("qemu", "amber", circle(11, 11, 8, 4), p("M10 11L19 14L23 22L16 19Z"))
    add(
        "distrobox",
        "blue",
        p("M2 7L12 2L22 7V17L12 22L2 17Z"),
        line("M3 7L12 12L21 7M12 12V21M8 5L16 9", 1.9),
    )
    add(
        "docker",
        "blue",
        p("M1 12H17Q16 7 18 6Q21 8 20 10L23 11Q22 14 19 14Q16 21 8 20Q2 20 1 12Z"),
        "".join(
            box(x, y, 3.3, 3.1, 0.4)
            for x, y in [(2, 8), (6, 8), (10, 8), (14, 8), (6, 4), (10, 4), (10, 0.6)]
        ),
    )
    add(
        "kubernetes",
        "blue",
        p("M12 1L21 6L23 15L17 22H7L1 15L3 6Z"),
        circle(12, 12, 6, 1.5) + repeat(line("M12 4V12", 1.5), 7),
    )
    add(
        "terraform",
        "violet",
        p("M2 3L8 6V13L2 10ZM16 6L22 3V10L16 13Z"),
        p("M9 6L15 9V15L9 12ZM9 14L15 17V23L9 20Z"),
    )
    add("ansible", "ice", disc, line("M5 18L12 5L19 18L10 12", 2.2))
    add(
        "nix-snowflake",
        "aqua",
        repeat(line("M12 12V2M12 7L8 4", 2), 3),
        repeat(line("M12 12V22M12 17L16 20", 2), 3),
    )
    add(
        "github",
        "ice",
        disc,
        p(
            "M6 6L9 7Q12 6 15 7L18 6V10Q20 15 14 16L15 22H9V19Q5 19 4 15L9 17L10 16Q4 15 6 10Z"
        ),
    )
    add(
        "gitlab", "amber", p("M1 13L5 2L8 10H16L19 2L23 13L12 22Z"), p("M6 9H18L12 22Z")
    )
    add(
        "meld",
        "mint",
        line("M5 4V20M19 4V20", 2.6),
        line("M5 6H10L14 12H19M5 18H10L14 12", 2.4)
        + dot(5, 6, 2.4)
        + dot(19, 12, 2.4)
        + dot(5, 18, 2.4),
    )
    add("postman", "amber", disc, p("M4 19L10 10L20 4L14 14L10 13ZM11 15L14 16L10 19Z"))
    add(
        "dbeaver",
        "amber",
        box(4, 5, 16, 15, 2.5),
        p("M4 6C4 1 20 1 20 6C20 11 4 11 4 6Z")
        + line("M4 12Q12 17 20 12M4 17Q12 22 20 17"),
    )
    add(
        "jetbrains-toolbox",
        "rose",
        rot(box(3, 3, 18, 18, 3), 15, 12, 12),
        line("M6 8H10M14 8H18M8 8V13Q8 15 6 14M16 8V14M6 18H13"),
    )
    add(
        "Alacritty",
        "amber",
        p("M2 22L10 2H14L22 22L16 17L12 7L8 17Z"),
        p("M8 22L12 12L16 22L12 18Z"),
    )
    add(
        "wezterm",
        "violet",
        box(1, 4, 22, 16, 3),
        line("M5 9L8 16L12 10L16 16L19 9", 2.4),
    )
    add("tmux", "mint", screen, line("M11 4V17M11 10H21M8 21H16"))
    add(
        "ghostty",
        "blue",
        p("M3 21V11C3 -1 21 -1 21 11V21L16 18L12 21L8 18Z"),
        dot(9, 11, 1.8) + dot(15, 11, 1.8),
    )
    add(
        "neovim",
        "mint",
        p("M2 6L7 2V22L2 18ZM17 2L22 6V18L17 22Z"),
        p("M7 2L17 15V22L7 9Z"),
    )
    add(
        "emacs",
        "violet",
        disc,
        line("M17 7Q10 4 7 8Q6 11 14 11Q2 14 8 17Q12 19 18 15", 2.5),
    )
    add(
        "vscode",
        "blue",
        p("M16 2L22 5V19L16 22Z"),
        p("M2 6L5 5L16 13V19L2 8ZM2 16L16 3V10L5 19L2 18Z"),
    )
    add("zed", "aqua", line("M3 14V3H14M21 10V21H10"), line("M8 7H17L7 17H16", 2.6))
    add(
        "sublime-text",
        "amber",
        box(),
        p("M6 8L18 5V9L10 11L18 13V17L6 20V16L14 14L6 12Z"),
    )
    add("cursor", "ice", p("M2 7L12 1L22 7V17L12 23L2 17Z"), p("M3 7H21L12 22V12Z"))
    add("burpsuite", "amber", box(), line("M6 8H14L9 16H18M12 3V8M12 16V21", 2.1))
    add(
        "ghidra",
        "red",
        circle(12, 12, 9, 2.5),
        p("M4 13L8 4L11 8L19 10L17 14L11 12L16 20L9 17L8 12Z"),
    )
    add(
        "tools-report-bug",
        "red",
        box(6, 6, 12, 15, 6),
        line(
            "M9 6L7 3M15 6L17 3M12 11V20M3 9L6 11H18L21 9M3 15H6M18 15H21M4 20L7 18M17 18L20 20"
        ),
    )
    add(
        "figma",
        "rose",
        box(5, 2, 14, 6.7, 3.35) + box(5, 8.65, 7, 6.7, 3.35),
        dot(15.5, 12, 3.35) + p("M8.5 15.35H12V19A3.5 3.5 0 1 1 8.5 15.35Z"),
    )
    add("davinci-resolve", "blue", disc, repeat(p("M12 11C2 1 22 1 12 11Z"), 3))
    add("darktable", "gold", circle(12, 12, 10, 1.8), repeat(p("M5 8L10 3L15 8Z"), 6))
    add(
        "handbrake",
        "amber",
        p("M4 7H20L12 16Z"),
        line("M12 16V21M8 21H16M5 7H19M8 10L4 2H2") + circle(18, 6, 3, 1.7),
    )
    add(
        "easyeffects",
        "aqua",
        line("M5 4V20M12 4V20M19 4V20", 2.5),
        dot(5, 10, 3) + dot(12, 15, 3) + dot(19, 7, 3),
    )
    add("flathub", "blue", p("M2 8L7 3H17L22 8L12 21Z"), p("M7 4L12 20L17 4L12 8Z"))
    add(
        "grafana",
        "amber",
        repeat(line("M12 2V4", 3), 8),
        line("M14 13Q14 9 10 11Q6 15 12 18C20 20 23 8 14 6C4 3 0 16 10 21", 2.2),
    )
    add("htop", "mint", screen, line("M5 7H18M5 10H13M5 13H8M9 21H15"))
    add(
        "hwinfo",
        "ice",
        box(5, 5, 14, 14, 2),
        box(9, 9, 6, 6, 1) + repeat(line("M8 2V5M12 2V5M16 2V5", 1.7), 4),
    )
    add(
        "kdf",
        "violet",
        disc,
        p("M12 12V2A10 10 0 0 1 22 12ZM12 14H22A10 10 0 0 1 17 21Z"),
    )
    add(
        "kinfocenter",
        "blue",
        disc,
        dot(12, 7, 1.8) + line("M10 11H12V17M10 17H15", 2.5),
    )
    add(
        "kmenuedit",
        "aqua",
        line("M3 6H17M3 12H10M3 18H6", 2.6),
        p("M9 21L10 16L19 7Q23 7 23 11L14 20Z"),
    )
    add("lutris", "amber", disc, p("M5 8L10 10L14 5L20 7L16 10L14 16L9 20L10 14L5 15Z"))
    add(
        "minecraft",
        "mint",
        box(2, 2, 20, 20, 2),
        box(5, 6, 5, 5, 0)
        + box(14, 6, 5, 5, 0)
        + p("M10 11H14V13H16V19H13V16H11V19H8V13H10Z"),
    )
    add("missioncenter", "rose", disc, line("M2 13H7L10 6L14 18L17 10L19 13H22", 2.2))
    add(
        "preferences-desktop-emoticons",
        "gold",
        disc,
        dot(8, 10) + dot(16, 10) + line("M7 15Q12 20 17 15", 2),
    )
    add(
        "preferences-desktop-theme",
        "violet",
        dot(7.5, 15, 6.3) + dot(16.5, 15, 6.3),
        dot(12, 8, 6.5),
    )
    add(
        "preferences-system-power",
        "mint",
        box(4, 5, 16, 16, 3) + box(9, 2, 6, 3, 1),
        p("M14 6L7 14H11L10 19L17 11H13Z"),
    )
    add(
        "retroarch",
        "ice",
        p("M5 4H8V7H16V4H19V7H22V17H19V20H16V17H8V20H5V17H2V7H5Z"),
        box(6, 10, 4, 4, 0) + box(14, 10, 4, 4, 0),
    )
    add(
        "system-lock-screen",
        "blue",
        box(4, 9, 16, 13, 2),
        line("M7 9V7A5 5 0 0 1 17 7V9", 2.5) + dot(12, 14, 2) + line("M12 14V17"),
    )
    add(
        "system-log-out",
        "amber",
        box(3, 2, 12, 20, 2),
        line("M9 12H22M17 7L22 12L17 17", 2.6),
    )
    add(
        "system-reboot",
        "blue",
        disc,
        line("M6 10A6.5 6.5 0 1 0 8 7L5 9M5 5V10H10", 2.2),
    )
    add("system-shutdown", "red", disc, line("M8 7A6.5 6.5 0 1 0 16 7M12 3V11", 2.4))
    add("timeshift", "mint", circle(12, 12, 9, 3), line("M12 6V13L16 15M2 5V11H8", 2.4))
    add("workspaces", "violet", box(2, 3, 15, 13, 2), box(7, 8, 15, 13, 2))
    add(
        "bleachbit",
        "aqua",
        p("M2 21L6 12L11 10L15 14L12 21Z"),
        line("M12 12L21 3M7 13L13 17M6 21L8 18", 2.5),
    )
    add(
        "cups",
        "ice",
        box(2, 7, 20, 11, 2),
        box(6, 2, 12, 5, 1) + box(6, 13, 12, 9, 1) + dot(18, 10, 1),
    )
    return icons


def controls():
    result = {
        "document-save-as": box(3, 2, 16, 19, 2)
        + line("M7 3V8H15V3")
        + p("M10 21L11 17L19 9L22 12L14 20Z"),
        "view-hidden": p("M1 12Q12 -3 23 12Q12 27 1 12Z")
        + circle(12, 12, 4)
        + line("M4 3L20 21", 2.6),
        "view-split-left-right": box(2, 3, 20, 18, 2) + line("M12 4V20", 2.4),
    }
    return {
        k: v.replace('fill="currentColor"', 'fill="currentColor" opacity=".36"', 1)
        for k, v in result.items()
    }


def status():
    def dim(s):
        return g(s, "", 0.32)

    sun = repeat(line("M12 2V4"), 8)
    moon = p("M18 18A9 9 0 0 1 7 3A10 10 0 1 0 21 17Z")
    cloud = p("M7 21A5 5 0 0 1 6 11A7 7 0 0 1 19 12A4.5 4.5 0 0 1 18 21Z")
    camera = dim(box(2, 6, 20, 15, 3) + box(8, 3, 8, 4, 1))
    off = line("M3 3L21 21", 2.4)
    bt = line("M5 6L18 16L11 22V2L18 8L5 18", 2.1)
    update = dim(dot(12, 12, 10))
    result = {
        "battery-missing": dim(box(1, 6, 19, 12, 2))
        + line("M22 10V14M8 9L14 15M8 15L14 9"),
        "battery-profile-performance": dim(dot(12, 12, 10))
        + p("M14 2L5 14H11L10 22L19 10H13Z"),
        "battery-profile-powersave": dim(p("M3 19Q2 4 21 3Q22 22 3 19Z"))
        + line("M3 21L16 8M10 14V9M10 14H15"),
        "speedometer": dim(dot(12, 12, 10))
        + line("M5 15A7 7 0 0 1 17 7M12 14L20 7")
        + dot(12, 14, 2.4),
        "audio-volume-high-danger": p("M2 9H6L12 4V20L6 15H2Z")
        + line("M17 5V13", 3)
        + dot(17, 18, 1.7),
        "brightness-high": sun + dot(12, 12, 6),
        "brightness-low": dim(sun) + circle(12, 12, 4, 2),
        "camera-on": camera + circle(12, 13, 4),
        "camera-off": camera + off,
        "caps-lock-on": p("M2 12L12 2L22 12H17V16H7V12Z") + box(6, 19, 12, 3, 1),
        "device-notifier": dim(box(3, 2, 18, 20, 3))
        + p("M6 13L12 6L18 13Z")
        + line("M7 17H17"),
        "network-bluetooth": bt,
        "network-bluetooth-activated": bt + dot(3, 12, 1.45) + dot(21, 12, 1.45),
        "network-bluetooth-inactive": dim(bt) + off,
        "network-flightmode-on": p(
            "M1 14V11L10 7V4Q12 -1 14 4V7L23 11V14L14 12V18L17 20V22L12 21L7 22V20L10 18V12Z"
        ),
        "network-wired-disconnected": dim(box(2, 4, 20, 15, 2))
        + line("M9 8L15 14M9 14L15 8M8 22H16", 2.3),
        "network-wireless-disconnected": dim(p("M1 7Q12 -2 23 7L12 22Z")) + off,
        "redshift-status-on": moon + dot(15, 7, 3),
        "redshift-status-day": dim(sun) + dot(12, 12, 5),
        "redshift-status-off": dim(moon) + off,
        "update-high": update + line("M12 6V13", 3) + dot(12, 17, 1.6),
        "update-medium": update + line("M12 6V15M7 11L12 16L17 11", 2.3),
        "update-low": update + dot(12, 12, 3.5),
        "update-none": update + line("M6 12L10 16L18 8", 2.5),
        "weather-few-clouds": dot(7, 7, 5) + dim(cloud),
    }
    for level in (0, 20, 40, 60, 80, 100):
        result[f"network-mobile-{level}"] = "".join(
            g(
                box(2 + 4.2 * i, 17 - 3 * i, 3, 4 + 3 * i, 1),
                "",
                1 if i * 20 < level else 0.25,
            )
            for i in range(5)
        )
    for level in (0, 20, 40, 60, 75, 80, 100):
        for locked in (False, True):
            # Five bands plus a separate padlock. Preserve the lowest signal dot.
            bands = [dot(12, 20, 1.8)] + [
                line(
                    f"M{12 - i * 2.6} {20 - i * 3.5} Q12 {20 - i * 5.5} {12 + i * 2.6} {20 - i * 3.5}",
                    2.1,
                )
                for i in range(1, 5)
            ]
            wifi = "".join(
                g(s, "", max(0.23, min(1, level / 20 - i))) for i, s in enumerate(bands)
            )
            if locked:
                wifi = (
                    g(wifi, "translate(-.3 1) scale(.91)")
                    + box(15.5, 16, 8, 6, 1)
                    + line("M17 16V14A2.5 2.5 0 0 1 22 14V16", 1.65)
                )
            result[f"network-wireless-{level}" + ("-locked" if locked else "")] = wifi
    return result
