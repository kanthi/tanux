"""Individual application metaphors for CX Splash."""

from art import bead, g, l, lift, o, p, r, rot, shift, sq


def landscape():
    return (
        r(22, 25, 56, 47, 6, "ocean", "rim")
        + bead(38, 39, 7, "gold")
        + p("M22 62L39 48L50 56L63 41L78 55V67Q78 72 72 72H28Q22 72 22 66Z", "glass")
        + p("M22 63Q37 55 51 61T78 57V66Q78 72 72 72H28Q22 72 22 66Z", "jade")
    )


def screen():
    return lift(sq(11, 21, 78, 58), "steel") + r(16, 26, 68, 48, 10, "scope", "rim")


def note():
    return (
        p("M39 63V33L69 26V56H63V39L45 43V63Z", "glass")
        + bead(35, 63, 10, "glass")
        + bead(59, 56, 10, "glass")
    )


def office():
    # The page fold identifies the suite. Content fills the page at small sizes.
    page = lift("M20 24Q20 13 31 13H56L80 37V76Q80 87 69 87H31Q20 87 20 76Z", "glass")
    page += p("M55 15V31Q55 40 64 40H78Z", "#bdcde1") + lift(
        "M56 13V29Q56 37 64 37H80Z", "metal", 0.6
    )
    table = r(29, 43, 42, 33, 4, "jade") + l(
        "M30 54H70M30 65H70M44 44V75M58 44V75", "#ddffec", 2
    )
    writer = r(30, 28, 17, 9, 2, "ocean") + l(
        "M32 47H68M32 56H68M32 65H68M32 74H54", "#2456a7", 4
    )
    drawing = rot(r(32, 43, 29, 29, 4, "gold", "rim"), -18, 46, 57) + bead(
        57, 62, 15, "peach"
    )
    data = l("M32 51V68C32 80 68 80 68 68V51", "#522897", 3) + p(
        "M31 48H69V68C69 80 31 80 31 68Z", "purple"
    )
    data += p("M31 48C31 35 69 35 69 48S31 61 31 48Z", "pearl", "#814ec1", 2) + l(
        "M32 58C32 68 68 68 68 58", "#f8daff", 2
    )
    slides = (
        l("M50 65V71M41 76L50 70L59 76", "#a34522", 4)
        + r(28, 42, 44, 25, 3, "peach", "rim")
        + p("M45 47L57 54L45 61Z", "snow")
    )
    formula = l("M66 48V44H35L50 59L35 74H66V70", "#4a505e", 5)
    home = "".join(
        r(x, y, 16, 15, 3, c, "rim")
        for x, y, c in [
            (32, 42, "blue"),
            (52, 42, "jade"),
            (32, 61, "peach"),
            (52, 61, "purple"),
        ]
    )
    return {
        "libreoffice-" + name: (mat, page + content)
        for name, mat, content in [
            ("base", "purple", data),
            ("impress", "peach", slides),
            ("calc", "jade", table),
            ("writer", "blue", writer),
            ("math", "gray", formula),
            ("draw", "gold", drawing),
            ("startcenter", "tin", home),
        ]
    }


def collection():
    icons = office()

    def add(names, mat, body):
        for name in names.split():
            icons[name] = (mat, body)

    # Files, capture and editing
    zipline = r(39, 4, 22, 66, 3, "warm") + "".join(
        r(40 + i % 2 * 8, 6 + i * 5, 12, 4, 1, "metal") for i in range(11)
    )
    zipline += (
        lift("M37 48H63L60 67H40Z", "foil")
        + lift("M44 56H56L61 81Q61 86 56 86H44Q39 86 39 81Z", "metal")
        + r(45, 70, 10, 11, 3, "iron")
        + bead(50, 57, 4, "chrome")
    )
    add("ark", "gold", zipline)
    corners = "".join(
        rot(l("M15 35V22Q15 15 22 15H35", "snow", 5), a) for a in range(0, 360, 90)
    )
    add("spectacle", "indigo", landscape() + corners + bead(74, 26, 9, "ruby"))
    add(
        "koko",
        "lake",
        rot(lift(sq(15, 18, 70, 64), "paper"), -13)
        + rot(lift(sq(16, 19, 68, 62), "snow") + landscape(), 9),
    )
    editor = lift(sq(14, 14, 72, 72), "ink") + r(18, 18, 64, 64, 13, "scope")
    editor += "".join(
        o(29 + i * 8, 27, 2.4, c) for i, c in enumerate(["ruby", "gold", "leaf"])
    )
    editor += (
        l("M38 42L27 52L38 62M61 42L72 52L61 62", "aqua", 5)
        + l("M55 38L44 67", "#fff", 4)
        + l("M61 72H72", "#ffac53", 3)
    )
    add("accessories-text-editor", "blue", editor)
    add(
        "applications-development",
        "purple",
        lift(sq(12, 23, 76, 54), "grape")
        + l("M34 38L22 50L34 62M66 38L78 50L66 62M55 32L45 68", "glass", 6),
    )
    add(
        "klipper",
        "lake",
        lift(sq(20, 17, 60, 69), "leather")
        + r(25, 23, 50, 57, 5, "paper")
        + l("M33 42H65M33 52H58M33 62H51", "#ab9384", 3)
        + lift("M35 31V19H42A8 8 0 0 1 58 19H65V31Z", "metal")
        + o(50, 19, 3, "key")
        + rot(
            l("M69 72V54C69 45 81 45 81 54V74C81 87 63 87 63 74V56", "#216acc", 3),
            19,
            72,
            64,
        ),
    )
    add(
        "skanpage",
        "tin",
        lift(sq(15, 15, 70, 70), "ink")
        + r(26, 21, 48, 57, 5, "glass")
        + l("M35 32H65M35 41H55M35 60H64M35 68H50", "#8a97ad", 3)
        + g(r(20, 23, 60, 29, 5, "aqua"), "", 0.43)
        + l("M19 52H81", "#006dbb", 6)
        + l("M19 52H81", "#92ffff", 3),
    )
    book = (
        lift("M12 24Q29 17 50 26Q70 17 88 24V78Q67 72 50 81Q33 72 12 78Z", "leather")
        + p(
            "M15 19Q32 12 50 22Q68 12 85 19V72Q64 67 50 77Q35 67 15 72Z", "paper", "rim"
        )
        + l("M50 23V74", "#bd987e", 1.8)
    )
    book += "".join(
        l(f"M23 {y}Q31 {y - 2} 42 {y + 2}M58 {y + 2}Q68 {y - 2} 77 {y}", "#988167", 2)
        for y in range(32, 66, 9)
    )
    add(
        "accessories-dictionary",
        "leather",
        book + p("M62 18L73 17V49L67 44L62 49Z", "ruby"),
    )
    add(
        "okular",
        "red",
        book
        + shift(
            g(
                l("M58 58L81 81", "#292734", 10)
                + bead(43, 43, 22, "aqua")
                + o(43, 43, 17, "ocean", "glass", 4)
                + l("M34 39Q36 34 42 34", "#fff", 2.5)
            ),
            5,
            4,
        ),
    )

    # Playback, capture and creation
    add(
        "rhythmbox",
        "ink",
        bead(50, 53, 37, "iron")
        + o(50, 53, 31, "grip", "#15161d", 4)
        + bead(50, 53, 15, "copper"),
    )
    add(
        "amarok",
        "ocean",
        lift("M17 62L30 44L32 18L46 29L61 17L69 38L83 51L75 80L53 67L30 73Z", "glass")
        + p("M33 46L44 48L37 52ZM17 62L28 59L24 66Z", "#172548")
        + p("M60 38L77 52L72 70L52 58Z", "lake"),
    )
    bars = "".join(
        r(24 + 7 * i, 50 - h / 2, 4.8, h, 2.4, "gold" if i in (2, 3, 6) else "peach")
        for i, h in enumerate([9, 22, 39, 23, 15, 33, 26, 10])
    )
    add("audacious", "peach", screen() + bars)
    add("applications-multimedia", "purple", bead(50, 50, 35, "grape") + note())
    add(
        "audacity",
        "snow",
        bars
        + l("M18 55V47A32 32 0 0 1 82 47V55", "ocean", 8)
        + r(12, 45, 14, 29, 6, "ocean", "rim")
        + r(74, 45, 14, 29, 6, "ocean", "rim"),
    )
    add(
        "audio-input-microphone-app",
        "pink",
        l("M26 45A24 24 0 0 0 74 45M50 70V83M36 83H64", "metal", 6)
        + lift(sq(34, 13, 32, 46), "glass")
        + l("M35 30H43M35 38H43M57 30H65M57 38H65", "#956c82", 3),
    )
    add(
        "multimedia-video-player",
        "coal",
        bead(50, 50, 36, "rose")
        + lift("M40 31Q40 28 44 30L71 48Q74 50 71 52L44 70Q40 72 40 69Z", "glass"),
    )
    timeline = (
        lift(sq(12, 20, 76, 60), "night")
        + r(18, 31, 23, 13, 2, "aqua")
        + r(44, 31, 38, 13, 2, "ocean")
        + r(18, 48, 64, 10, 2, "jade")
        + r(28, 62, 54, 9, 2, "purple")
    )
    add(
        "kdenlive",
        "lake",
        timeline
        + g(bars, "translate(1 47) scale(1 .12)")
        + l("M53 24V78", "#fff", 2.3)
        + p("M46 19H60V26L53 34L46 26Z", "ruby", "rim"),
    )
    add(
        "obs",
        "steel",
        o(50, 50, 36, "coal", "metal", 3)
        + "".join(
            rot(
                p(
                    "M44 19C18 27 23 62 48 63C60 64 68 57 70 49C53 65 28 43 44 19Z",
                    "glass",
                ),
                i,
            )
            for i in (0, 120, 240)
        ),
    )
    add(
        "blender",
        "snow",
        lift(
            "M13 43L41 41L26 31Q21 25 30 25L51 30L42 20Q39 14 47 16L78 37C101 57 75 90 48 80Q29 73 30 56L18 63Q10 66 13 58L24 49H13Q7 46 13 43Z",
            "copper",
        )
        + o(58, 56, 19, "snow")
        + bead(58, 56, 14, "ocean"),
    )
    pen = (
        lift("M50 11L77 59L61 72H39L23 59Z", "metal")
        + l("M50 15V48", "#313443", 3)
        + o(50, 48, 6, "ink")
        + r(34, 70, 32, 12, 4, "foil", "rim")
    )
    add("org.inkscape.Inkscape", "coal", pen)
    fan = "".join(
        rot(lift(sq(19, 13, 22, 70), c) + r(22, 19, 16, 16, 3, "glass"), a, 30, 72)
        for a, c in [
            (88, "purple"),
            (65, "ocean"),
            (43, "leaf"),
            (22, "gold"),
            (0, "ruby"),
        ]
    )
    add("kcolorchooser", "snow", fan + bead(30, 72, 5, "chrome"))

    # Network and communication
    compass = bead(50, 50, 37, "ocean") + "".join(
        rot(l("M50 17V21", "glass", 2), a) for a in range(0, 360, 15)
    )
    add(
        "org.kde.konqueror",
        "tin",
        compass
        + lift("M29 71L42 42L71 29L58 58Z", "snow")
        + p("M42 42L71 29L58 58Z", "ruby")
        + bead(50, 50, 4, "metal"),
    )
    cloud = lift(
        "M27 70A16 16 0 1 1 28 38A23 23 0 0 1 72 40A15 15 0 0 1 73 70Z", "glass"
    )
    add(
        "internet-services",
        "mint",
        cloud + l("M39 50L50 61L61 50M50 61V37", "#1788ac", 5),
    )
    add(
        "nextcloud",
        "ocean",
        o(50, 50, 16, "none", "glass", 7)
        + o(19, 50, 8, "none", "glass", 6)
        + o(81, 50, 8, "none", "glass", 6)
        + l("M28 50H33M67 50H72", "#fff", 6),
    )
    add(
        "discord",
        "indigo",
        lift(
            "M14 69Q15 43 27 29L40 25L43 31Q50 30 57 31L60 25L73 29Q85 43 86 69Q77 75 66 77L61 70L68 65Q50 73 32 65L39 70L34 77Q23 75 14 69Z",
            "glass",
        )
        + o(37, 51, 6, "indigo")
        + o(63, 51, 6, "indigo"),
    )
    bubble = "M25 75L29 63A27 27 0 1 1 39 73Z"
    add(
        "signal-desktop",
        "ocean",
        lift(bubble, "glass")
        + g(
            l("M16 84L21 64A34 34 0 1 1 37 80Z", "snow", 2.5).replace(
                "<path ", '<path stroke-dasharray="5 6" '
            )
        ),
    )
    phone = (
        lift(sq(15, 13, 44, 74), "coal")
        + r(19, 18, 36, 63, 7, "aqua")
        + r(29, 19, 16, 4, 2, "coal")
        + l("M31 78H43", "#fff", 2)
    )
    add(
        "kdeconnect-sms",
        "jade",
        phone
        + lift(
            "M42 44Q42 34 54 34H77Q89 34 89 46V59Q89 69 78 69L80 77L66 69H54Q42 69 42 58Z",
            "apple",
        )
        + "".join(o(x, 52, 2.6, "jade") for x in (54, 65, 76)),
    )
    add(
        "org.kde.kdeconnect.app",
        "mint",
        shift(phone, 23, 0)
        + rot(
            lift(sq(12, 39, 32, 46), "metal") + r(15, 43, 26, 37, 6, "ocean"),
            -6,
            28,
            62,
        )
        + l("M18 32Q20 20 32 18M68 82Q80 80 82 68", "snow", 4),
    )
    add(
        "preferences-system-network",
        "lake",
        lift(sq(12, 50, 76, 26), "steel")
        + l("M20 50V26M80 50V26", "iron", 4)
        + l("M33 29Q50 15 67 29M40 37Q50 28 60 37", "ocean", 5)
        + bead(50, 44, 3, "blue")
        + "".join(bead(x, 63, 2.8, "leaf") for x in (24, 34, 44))
        + r(57, 60, 22, 6, 2, "key"),
    )
    add(
        "org.qbittorrent.qBittorrent",
        "blue",
        bead(50, 50, 37, "ocean")
        + o(35, 50, 10, "none", "#99dcff", 5)
        + o(65, 50, 10, "none", "#fff", 5)
        + l("M45 40V71", "#99dcff", 5)
        + l("M55 30V60", "#fff", 5),
    )
    add(
        "wireshark",
        "ocean",
        lift("M15 70C37 56 32 29 75 16Q55 44 82 70Z", "glass")
        + p("M11 70Q26 58 43 67T89 62Q82 86 51 79T11 70Z", "aqua", "rim"),
    )
    add(
        "steam",
        "ink",
        o(50, 50, 38, "scope", "rim")
        + p("M30 56L46 48L51 34L73 49L61 54L48 69Z", "glass")
        + o(64, 38, 16, "coal", "glass", 6)
        + o(64, 38, 10, "none", "glass", 2)
        + o(36, 64, 11, "ink", "glass", 3)
        + l("M12 54L36 64", "glass", 10),
    )

    # System, storage, trust
    add(
        "utilities-terminal-emulator",
        "steel",
        screen() + l("M28 38L42 49L28 60M49 60H68", "#86fbff", 5),
    )
    add(
        "preferences-desktop-display",
        "ink",
        r(44, 68, 12, 13, 2, "foil")
        + r(32, 79, 36, 5, 2, "metal")
        + lift(sq(10, 17, 80, 55), "metal")
        + r(14, 21, 72, 47, 8, "indigo")
        + p("M14 51Q29 67 51 42T86 41V60Q86 68 78 68H21Q14 68 14 60Z", "aqua"),
    )
    cube = (
        lift("M50 13L83 31V69L50 87L17 69V31Z", "aqua")
        + p("M17 31L50 49L83 31L50 13Z", "glass", "rim")
        + p("M50 49L83 31V69L50 87Z", "ocean", "rim")
    )
    add("virtualbox", "tin", cube + l("M25 45L31 67L41 54", "#fff", 4))
    add(
        "org.kde.khelpcenter",
        "blue",
        bead(50, 50, 36, "glass")
        + l("M36 39C39 15 80 31 58 48Q49 54 49 59", "#316acc", 8)
        + bead(49, 72, 4.8, "ocean"),
    )
    rocket = (
        lift("M37 52Q37 30 50 13Q63 30 63 52L72 68L59 65H41L28 68Z", "glass")
        + bead(50, 40, 7, "ocean")
        + p("M42 69Q41 77 50 88Q59 77 58 69Z", "gold", "rim")
    )
    add(
        "plasma-welcome",
        "purple",
        rot(rocket, 40)
        + p("M24 19Q25 27 33 28Q25 29 24 37Q23 29 15 28Q23 27 24 19Z", "snow"),
    )
    disk = (
        lift(sq(14, 16, 72, 68), "metal")
        + bead(50, 46, 25, "iron")
        + bead(50, 46, 8, "foil")
        + r(23, 74, 53, 4, 2, "key")
        + bead(71, 76, 1.8, "leaf")
    )
    add("anaconda", "lake", disk + lift("M43 22H57V44H69L50 64L31 44H43Z", "leaf"))
    add(
        "kbackup",
        "mint",
        disk
        + o(47, 46, 21, "glass", "rim")
        + l("M47 32V46L57 52", "#245754", 4)
        + l("M68 63A27 27 0 1 0 21 48M15 41L21 49L29 42", "#058b79", 5),
    )
    add(
        "org.kde.partitionmanager",
        "ink",
        disk
        + r(18, 44, 64, 25, 5, "coal")
        + r(21, 47, 17, 19, 3, "leaf")
        + r(41, 47, 26, 19, 3, "aqua")
        + r(70, 47, 9, 19, 2, "gold"),
    )
    add(
        "org.kde.isoimagewriter",
        "purple",
        o(37, 41, 26, "disc", "rim")
        + o(37, 41, 7, "coal", "rim")
        + r(56, 28, 22, 24, 1, "metal", "rim")
        + r(60, 33, 5, 7, 1, "key")
        + r(69, 33, 5, 7, 1, "key")
        + lift(sq(50, 45, 34, 42), "ink")
        + l("M67 55V76M59 68L67 76L75 68", "#86ff65", 4),
    )
    add(
        "utilities-keyring",
        "gold",
        o(40, 30, 18, "none", "iron", 6)
        + rot(
            lift("M43 50A17 17 0 1 1 57 50V81H44V73H36V63H43Z", "metal")
            + o(50, 30, 6, "key"),
            -36,
        )
        + l("M35 13Q48 11 50 26", "metal", 5),
    )
    add(
        "org.kde.kleopatra",
        "purple",
        lift(sq(19, 14, 61, 67), "paper")
        + l("M31 29H68M31 38H59M31 47H52", "#b19379", 3)
        + p("M51 66L48 88L61 81L73 88L71 66Z", "ruby")
        + bead(61, 60, 16, "copper")
        + l("M54 60L59 65L68 55", "#fff", 3),
    )
    add(
        "firewall-config",
        "cherry",
        "".join(
            r(x, 44 + i * 13, w, 11, 2, "copper", "rim")
            for i in range(3)
            for x, w in (
                [(15, 21), (39, 22), (64, 21)] if i != 1 else [(15, 32), (50, 35)]
            )
        )
        + lift(
            "M51 71Q22 67 34 33L42 42Q52 33 47 13Q63 21 63 42L71 33Q82 66 51 71Z",
            "ruby",
        )
        + p("M51 69Q37 65 53 44Q68 65 51 69Z", "gold"),
    )
    return icons
