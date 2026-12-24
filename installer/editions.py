"""Single edition table for Tanux Everything, Live Desktop, and Server ISOs."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Edition:
    id: str
    title: str
    iso_kind: str  # "everything" | "server" | "live"
    packages: List[str]
    services_enable: List[str]
    graphical: bool = True
    text_install: bool = False


FEDORA_VERSION = "45"

EVERYTHING_EDITIONS: List[Edition] = [
    Edition(
        id="kde",
        title="Tanux Workstation (KDE Plasma - CX Dimensional)",
        iso_kind="everything",
        packages=["@core", "tanux-desktop-kde"],
        services_enable=["sddm", "NetworkManager"],
        graphical=True,
    ),
    Edition(
        id="kdekute",
        title="Tanux KDEKute (Minimal KDE + Skue)",
        iso_kind="everything",
        packages=["@core", "tanux-desktop-kdekute"],
        services_enable=["sddm", "NetworkManager"],
        graphical=True,
    ),
    Edition(
        id="hyprland",
        title="Tanux Hyprland (Wayland Tiling)",
        iso_kind="everything",
        packages=["@core", "tanux-desktop-hyprland"],
        services_enable=["sddm", "NetworkManager"],
        graphical=True,
    ),
    Edition(
        id="security",
        title="Tanux Security Edition (Hardened KDE + Toolkit)",
        iso_kind="everything",
        packages=["@core", "tanux-security"],
        services_enable=["sddm", "NetworkManager", "firewalld"],
        graphical=True,
    ),
    Edition(
        id="server-minimal",
        title="Tanux Server: Minimal",
        iso_kind="everything",
        packages=["@core", "tanux-server"],
        services_enable=["sshd", "firewalld", "fail2ban", "dnf5-automatic.timer"],
        graphical=False,
    ),
    Edition(
        id="server-web",
        title="Tanux Server: Web (Caddy)",
        iso_kind="everything",
        packages=["@core", "tanux-server-web"],
        services_enable=["sshd", "firewalld", "fail2ban", "caddy", "dnf5-automatic.timer"],
        graphical=False,
    ),
    Edition(
        id="server-containers",
        title="Tanux Server: Containers (Podman)",
        iso_kind="everything",
        packages=["@core", "tanux-server-containers"],
        services_enable=["sshd", "firewalld", "fail2ban", "dnf5-automatic.timer"],
        graphical=False,
    ),
    Edition(
        id="server-db",
        title="Tanux Server: Database (PostgreSQL)",
        iso_kind="everything",
        packages=["@core", "tanux-server-db"],
        services_enable=["sshd", "firewalld", "fail2ban", "dnf5-automatic.timer"],
        graphical=False,
    ),
]

SERVER_EDITIONS: List[Edition] = [
    Edition(
        id="minimal",
        title="Tanux Server - Minimal (SSH Keys Only)",
        iso_kind="server",
        packages=["@core", "tanux-server"],
        services_enable=["sshd", "firewalld", "fail2ban", "dnf5-automatic.timer"],
        graphical=False,
        text_install=True,
    ),
    Edition(
        id="web",
        title="Tanux Server - Web (Caddy)",
        iso_kind="server",
        packages=["@core", "tanux-server-web"],
        services_enable=["sshd", "firewalld", "fail2ban", "caddy", "dnf5-automatic.timer"],
        graphical=False,
        text_install=True,
    ),
    Edition(
        id="ftp",
        title="Tanux Server - FTP (vsftpd)",
        iso_kind="server",
        packages=["@core", "tanux-server-ftp"],
        services_enable=["sshd", "firewalld", "fail2ban", "vsftpd", "dnf5-automatic.timer"],
        graphical=False,
        text_install=True,
    ),
    Edition(
        id="containers",
        title="Tanux Server - Containers (Podman)",
        iso_kind="server",
        packages=["@core", "tanux-server-containers"],
        services_enable=["sshd", "firewalld", "fail2ban", "dnf5-automatic.timer"],
        graphical=False,
        text_install=True,
    ),
    Edition(
        id="db",
        title="Tanux Server - Database (PostgreSQL)",
        iso_kind="server",
        packages=["@core", "tanux-server-db"],
        services_enable=["sshd", "firewalld", "fail2ban", "dnf5-automatic.timer"],
        graphical=False,
        text_install=True,
    ),
    Edition(
        id="custom",
        title="Tanux Server - Custom Role Selection",
        iso_kind="server",
        packages=["@core", "tanux-server"],
        services_enable=["sshd", "firewalld", "fail2ban", "dnf5-automatic.timer"],
        graphical=False,
        text_install=True,
    ),
]

LIVE_EDITION = Edition(
    id="live-kde",
    title="Tanux Live Desktop (KDE Plasma)",
    iso_kind="live",
    packages=[
        "@core",
        "@base-x",
        "tanux-desktop-kde",
        "plymouth-plugin-script",
        "sddm-wayland-plasma",
        "libglvnd-gles",
        "mesa-dri-drivers",
        "anaconda-live",
        "dracut-live",
        "isomd5sum",
        "livesys-scripts",
        "kernel",
        "grub2-efi-aa64",
        "grub2-efi-aa64-cdboot",
        "open-vm-tools",
        "open-vm-tools-desktop",
        "shim-aa64",
    ],
    services_enable=["sddm", "NetworkManager", "livesys", "vmtoolsd"],
    graphical=True,
)
