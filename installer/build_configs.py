#!/usr/bin/env python3
"""Generate Kickstarts and GRUB menus for Everything, Live Desktop, and Server ISOs."""

import argparse
import platform
from pathlib import Path
from editions import (
    EVERYTHING_EDITIONS,
    FEDORA_VERSION,
    LIVE_EDITION,
    SERVER_EDITIONS,
    Edition,
)


def render_netinstall_ks(ed: Edition) -> str:
    mode = "text" if ed.text_install else "graphical"
    pkgs = "\n".join(ed.packages)
    svcs = ",".join(ed.services_enable)
    target = "graphical.target" if ed.graphical else "multi-user.target"
    return f"""# Generated Kickstart for {ed.title}
{mode}
lang en_US.UTF-8
keyboard us
timezone UTC --utc
network --bootproto=dhcp --activate
firewall --enabled --service=ssh
selinux --enforcing

repo --name="fedora" --mirrorlist="https://mirrors.fedoraproject.org/mirrorlist?repo=fedora-{FEDORA_VERSION}&arch=$basearch"
repo --name="updates" --mirrorlist="https://mirrors.fedoraproject.org/mirrorlist?repo=updates-released-f{FEDORA_VERSION}&arch=$basearch"
repo --name="tanux" --baseurl="file:///run/install/repo/tanux-repo"

services --enabled="{svcs}"

%packages --excludeWeakdeps
{pkgs}
%end

%post --log=/root/tanux-post.log
systemctl set-default {target}
plymouth-set-default-theme tanux || true
%end
"""


def detect_arch() -> str:
    machine = platform.machine().lower()
    if machine in ("arm64", "aarch64"):
        return "aarch64"
    if machine in ("x86_64", "amd64"):
        return "x86_64"
    return machine


def live_packages_for_arch(packages: list[str], arch: str) -> list[str]:
    if arch == "x86_64":
        mapped = [
            p.replace("grub2-efi-aa64", "grub2-efi-x64").replace("shim-aa64", "shim-x64")
            for p in packages
        ]
        for extra in ("grub2-efi-x64-cdboot", "grub2-pc-modules"):
            if extra not in mapped:
                mapped.append(extra)
        return mapped
    return packages


def render_live_ks(ed: Edition, tanux_repo_url: str, arch: str = "aarch64") -> str:
    pkgs = "\n".join(live_packages_for_arch(ed.packages, arch))
    svcs = ",".join(ed.services_enable)
    return f"""# Generated Live Desktop Kickstart for {ed.title}
lang en_US.UTF-8
keyboard us
timezone UTC --utc
selinux --enforcing
firewall --enabled
xconfig --startxonboot
part / --size 8192 --fstype ext4
services --enabled="{svcs}"
network --bootproto=dhcp --device=link --activate
rootpw --lock
user --name=liveuser --groups=wheel --plaintext --password=""

url --mirrorlist="https://mirrors.fedoraproject.org/mirrorlist?repo=fedora-{FEDORA_VERSION}&arch=$basearch"
repo --name="updates" --mirrorlist="https://mirrors.fedoraproject.org/mirrorlist?repo=updates-released-f{FEDORA_VERSION}&arch=$basearch"
repo --name="tanux" --baseurl="{tanux_repo_url}"

%packages --excludeWeakdeps
{pkgs}
%end

%post --log=/root/tanux-live-post.log
systemctl set-default graphical.target

# Complete Tanux Aperture Plymouth boot splash
plymouth-set-default-theme -R tanux || plymouth-set-default-theme tanux || true

# System-wide dark theme, CX Dimensional icons, and Tanux Sint Plasma theme
mkdir -p /etc/xdg /etc/xdg/autostart /usr/local/bin /etc/sddm.conf.d
cat > /etc/xdg/kdeglobals <<'EOF'
[General]
ColorScheme=BreezeDark
TerminalApplication=konsole

[Icons]
Theme=cx-dimensional

[KDE]
LookAndFeelPackage=org.kde.breezedark.desktop
widgetStyle=Breeze
EOF

cat > /etc/xdg/plasmarc <<'EOF'
[Theme]
name=tanix-sint
EOF

cat > /etc/sddm.conf.d/autologin.conf <<'EOF'
[Autologin]
User=liveuser
Session=plasma
EOF

cat > /etc/sddm.conf.d/tanux-theme.conf <<'EOF'
[Theme]
Current=breeze
EOF

# First-login Live Plasma setup: dark scheme, CX Dimensional icons, Sint layout, wallpaper
cat > /usr/local/bin/tanux-live-setup <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
stamp="${{XDG_STATE_HOME:-$HOME/.local/state}}/tanux/live-setup-done"
[ -e "$stamp" ] && exit 0

for _ in $(seq 1 30); do
  sleep 2
  if command -v plasma-apply-colorscheme >/dev/null 2>&1; then
    plasma-apply-colorscheme BreezeDark || true
  fi
  if command -v plasma-apply-desktoptheme >/dev/null 2>&1; then
    plasma-apply-desktoptheme tanix-sint || true
  fi
  if [ -x /usr/libexec/plasma-changeicons ]; then
    /usr/libexec/plasma-changeicons cx-dimensional || true
  fi
  if plasma-apply-wallpaperimage /usr/share/backgrounds/tanux/arctic-aurora.jpg >/dev/null 2>&1; then
    if [ -r /usr/share/tanux/layouts/sint-layout.js ]; then
      busctl --user call org.kde.plasmashell /PlasmaShell \
        org.kde.PlasmaShell evaluateScript s "$(cat /usr/share/tanux/layouts/sint-layout.js)" || true
    fi
    plasma-apply-wallpaperimage /usr/share/backgrounds/tanux/arctic-aurora.jpg || true
    mkdir -p "$(dirname "$stamp")"
    touch "$stamp"
    exit 0
  fi
done
exit 0
EOF
chmod 0755 /usr/local/bin/tanux-live-setup

cat > /etc/xdg/autostart/tanux-live-setup.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Tanux Live Desktop Setup
Exec=/usr/local/bin/tanux-live-setup
OnlyShowIn=KDE;
NoDisplay=true
X-KDE-autostart-phase=2
EOF

# Mark Tanux identity in /etc/tanux-release without breaking Fedora DNF $releasever
if [ -r /usr/share/tanux/release ]; then
  cp /usr/share/tanux/release /etc/tanux-release
fi
%end
"""


def render_grub_cfg(title: str, editions: list[Edition], ks_prefix: str) -> str:
    entries = []
    for ed in editions:
        extra = " inst.text" if ed.text_install else ""
        entries.append(
            f"""menuentry '{ed.title}' --class {ed.id} {{
    linux /images/pxeboot/vmlinuz inst.stage2=hd:LABEL=TANUX-{FEDORA_VERSION} inst.ks=hd:LABEL=TANUX-{FEDORA_VERSION}:/{ks_prefix}/{ed.id}.ks{extra} quiet
    initrd /images/pxeboot/initrd.img
}}"""
        )
    body = "\n\n".join(entries)
    return f"""set default="0"
set timeout=15
set color_normal=white/black
set color_highlight=black/light-gray

# {title}
{body}
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--tanux-repo", default="file:///tmp/tanux-repo")
    parser.add_argument("--arch", default=detect_arch())
    args = parser.parse_args()

    ks_everything = args.out / "ks" / "everything"
    ks_server = args.out / "ks" / "server"
    ks_live = args.out / "ks" / "live"
    grub_dir = args.out / "grub"
    for d in (ks_everything, ks_server, ks_live, grub_dir):
        d.mkdir(parents=True, exist_ok=True)

    for ed in EVERYTHING_EDITIONS:
        (ks_everything / f"{ed.id}.ks").write_text(render_netinstall_ks(ed))

    for ed in SERVER_EDITIONS:
        (ks_server / f"{ed.id}.ks").write_text(render_netinstall_ks(ed))

    (ks_live / "tanux-live-kde.ks").write_text(
        render_live_ks(LIVE_EDITION, args.tanux_repo, args.arch)
    )

    (grub_dir / "grub-everything.cfg").write_text(
        render_grub_cfg("Tanux Everything ISO", EVERYTHING_EDITIONS, "ks/everything")
    )
    (grub_dir / "grub-server.cfg").write_text(
        render_grub_cfg("Tanux Server ISO", SERVER_EDITIONS, "ks/server")
    )
    print(f"Generated Kickstarts and GRUB configs in {args.out}")


if __name__ == "__main__":
    main()
