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

%packages
{pkgs}
%end

%post --log=/root/tanux-post.log
systemctl set-default {target}
if [ -f /usr/share/plymouth/themes/tanux/tanux.plymouth ]; then
  plymouth-set-default-theme -R tanux
fi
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
part / --size 12288 --fstype ext4
services --enabled="{svcs}"
network --bootproto=dhcp --device=link --activate
rootpw --lock
user --name=liveuser --groups=wheel --plaintext --password=""

url --mirrorlist="https://mirrors.fedoraproject.org/mirrorlist?repo=fedora-{FEDORA_VERSION}&arch=$basearch"
repo --name="updates" --mirrorlist="https://mirrors.fedoraproject.org/mirrorlist?repo=updates-released-f{FEDORA_VERSION}&arch=$basearch"
repo --name="tanux" --baseurl="{tanux_repo_url}"

%packages
{pkgs}
%end

%post --log=/root/tanux-live-post.log
systemctl set-default graphical.target

# RPM 6.1 takes a shared keyring lock even for unprivileged queries.
# Create the lock as root before the live filesystem is compressed.
rpm_lock="$(rpm --eval '%{{_dbpath}}')/.keyring.lock"
touch "$rpm_lock" && chmod 0644 "$rpm_lock"

# Complete Tanux Aperture Plymouth boot splash
mkdir -p /etc/plymouth
cat > /etc/plymouth/plymouthd.conf <<'EOF'
[Daemon]
Theme=tanux
ShowDelay=0
EOF
plymouth-set-default-theme -R tanux || plymouth-set-default-theme tanux || true

# System-wide CX Flow Plasma 6, stock KDE Breeze window decorations, and GTK defaults
mkdir -p /etc/xdg /etc/xdg/autostart /etc/gtk-3.0 /etc/gtk-4.0 /usr/local/bin /etc/sddm.conf.d /usr/share/sddm/themes/breeze
cat > /etc/xdg/kdeglobals <<'EOF'
[General]
ColorScheme=CXFlow
TerminalApplication=konsole
XftAntialias=true
XftHintStyle=hintslight
XftSubPixel=rgb
font=Inter,10,-1,5,400,0,0,0,0,0
menuFont=Inter,10,-1,5,500,0,0,0,0,0
smallestReadableFont=Inter,8,-1,5,400,0,0,0,0,0
toolBarFont=Inter,9,-1,5,400,0,0,0,0,0

[Icons]
Theme=cx-flow

[KDE]
AnimationDurationFactor=1
LookAndFeelPackage=org.tanux.cx-flow
DefaultLightLookAndFeel=org.tanux.agy-toka-light
DefaultDarkLookAndFeel=org.tanux.cx-flow
ScrollbarLeftClickNavigatesByPage=false
SingleClick=false
widgetStyle=Breeze

[WM]
activeFont=Inter,10,-1,5,600,0,0,0,0,0
EOF

cat > /etc/xdg/plasmarc <<'EOF'
[Theme]
name=cx-flow
EOF

cat > /etc/xdg/kwinrc <<'EOF'
[Compositing]
AnimationSpeed=3

[Effect-blur]
BlurStrength=10
NoiseStrength=2

[Plugins]
blurEnabled=true
magiclampEnabled=true
overviewEnabled=true
scaleEnabled=true
slideEnabled=true
wobblywindowsEnabled=false

[Windows]
AutoRaise=false
BorderlessMaximizedWindows=false
ElectricBorderMaximize=true
ElectricBorderTiling=true
FocusPolicy=ClickToFocus
Placement=Centered

[org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze
EOF

cat > /etc/xdg/breezerc <<'EOF'
[Common]
ShadowSize=ShadowMedium
ShadowStrength=140

[Style]
MenuOpacity=94
ScrollBarAddLineButtons=0
ScrollBarSubLineButtons=0
SplitterProxyEnabled=true
ToolBarDrawItemSeparator=false
ViewDrawFocusIndicator=false
WindowDragMode=WD_FULL
EOF

cat > /etc/xdg/kded6rc <<'EOF'
[Module-appmenu]
autoload=true
EOF

cat > /etc/gtk-3.0/settings.ini <<'EOF'
[Settings]
gtk-application-prefer-dark-theme=true
gtk-theme-name=Breeze-Dark
gtk-icon-theme-name=cx-flow
gtk-font-name=Inter 10
gtk-decoration-layout=:minimize,maximize,close
gtk-cursor-theme-name=breeze_cursors
gtk-enable-animations=true
gtk-overlay-scrolling=true
EOF

cat > /etc/gtk-4.0/settings.ini <<'EOF'
[Settings]
gtk-application-prefer-dark-theme=true
gtk-theme-name=Breeze-Dark
gtk-icon-theme-name=cx-flow
gtk-font-name=Inter 10
gtk-decoration-layout=:minimize,maximize,close
gtk-cursor-theme-name=breeze_cursors
gtk-enable-animations=true
gtk-overlay-scrolling=true
EOF

# About This System branding (Tanux Aperture logo + Tanux 45)
cat > /etc/xdg/kcm-about-distrorc <<'EOF'
[General]
LogoPath=/usr/share/pixmaps/tanux-logo.svg
Website=https://github.com/kanthi/tanux
Variant=Live Desktop
UseOSReleaseVersion=true
EOF

# Lock screen wallpaper + disable idle screen-off / dimming / auto-lock / auto-suspend
cat > /etc/xdg/kscreenlockerrc <<'EOF'
[Daemon]
Autolock=false
LockOnResume=false

[Greeter][Wallpaper][org.kde.image][General]
Image=/usr/share/backgrounds/tanux/tanux-flow.png
EOF

cat > /etc/xdg/powerdevilrc <<'EOF'
[AC][Display]
DimDisplayWhenIdle=false
TurnOffDisplayWhenIdle=false

[AC][SuspendAndShutdown]
AutoSuspendAction=0

[Battery][Display]
DimDisplayWhenIdle=false
TurnOffDisplayWhenIdle=false

[Battery][SuspendAndShutdown]
AutoSuspendAction=0

[LowBattery][Display]
DimDisplayWhenIdle=false
TurnOffDisplayWhenIdle=false

[LowBattery][SuspendAndShutdown]
AutoSuspendAction=0
EOF
if id liveuser >/dev/null 2>&1; then
  mkdir -p /home/liveuser/.config
  cp /etc/xdg/kscreenlockerrc /home/liveuser/.config/kscreenlockerrc
  cp /etc/xdg/powerdevilrc /home/liveuser/.config/powerdevilrc
  chown liveuser:liveuser /home/liveuser/.config/kscreenlockerrc /home/liveuser/.config/powerdevilrc
fi

# Tanux KDE Plasma startup splash screen (replaces default KDE gear splash)
cat > /etc/xdg/ksplashrc <<'EOF'
[KSplash]
Engine=KSplashQML
Theme=org.tanux.cx-flow
EOF
if id liveuser >/dev/null 2>&1; then
  mkdir -p /home/liveuser/.config
  cp /etc/xdg/ksplashrc /home/liveuser/.config/ksplashrc
  chown -R liveuser:liveuser /home/liveuser/.config
fi

# Suppress Fedora / KDE Plasma Welcome wizard on live boot
cat > /etc/xdg/plasma-welcomerc <<'EOF'
[General]
ShouldShow=false
LastSeenVersion=99.0
LiveEnvironment=false
EOF
if id liveuser >/dev/null 2>&1; then
  cp /etc/xdg/plasma-welcomerc /home/liveuser/.config/plasma-welcomerc
  chown liveuser:liveuser /home/liveuser/.config/plasma-welcomerc
fi
cat > /etc/xdg/autostart/org.kde.plasma-welcome.desktop <<'EOF'
[Desktop Entry]
Hidden=true
EOF

# Rebrand SDDM greeter background to Tanux
cat > /usr/share/sddm/themes/breeze/theme.conf.user <<'EOF'
[General]
type=image
color=#111215
background=/usr/share/backgrounds/tanux/tanux-flow.png
EOF

# Replace upstream Fedora logo pixmaps with Tanux Aperture logo
for img in /usr/share/pixmaps/fedora-logo*.svg /usr/share/pixmaps/system-logo*.svg; do
  [ -e "$img" ] || continue
  ln -sf /usr/share/pixmaps/tanux-logo.svg "$img"
done
for img in /usr/share/pixmaps/fedora-logo*.png /usr/share/pixmaps/system-logo*.png; do
  [ -e "$img" ] || continue
  if [ -r /usr/share/plymouth/themes/tanux/tanux-logo.png ]; then
    ln -sf /usr/share/plymouth/themes/tanux/tanux-logo.png "$img"
  fi
done

cat > /etc/sddm.conf.d/autologin.conf <<'EOF'
[Autologin]
User=liveuser
Session=plasma
EOF

cat > /etc/sddm.conf.d/tanux-theme.conf <<'EOF'
[Theme]
Current=breeze
CursorTheme=breeze_cursors
EOF

# First-login Live Plasma setup: CX Flow scheme/icons/theme, stock Breeze KWin, floating Flow dock layout, wallpaper
cat > /usr/local/bin/tanux-live-setup <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
stamp="${{XDG_STATE_HOME:-$HOME/.local/state}}/tanux/live-setup-done"
[ -e "$stamp" ] && exit 0

mkdir -p "${{XDG_CONFIG_HOME:-$HOME/.config}}"
cat > "${{XDG_CONFIG_HOME:-$HOME/.config}}/ksplashrc" <<'KSPLASH_EOF'
[KSplash]
Engine=KSplashQML
Theme=org.tanux.cx-flow
KSPLASH_EOF

for _ in $(seq 1 30); do
  sleep 2
  if command -v plasma-apply-colorscheme >/dev/null 2>&1; then
    plasma-apply-colorscheme CXFlow || true
  fi
  if command -v plasma-apply-desktoptheme >/dev/null 2>&1; then
    plasma-apply-desktoptheme cx-flow || true
  fi
  if [ -x /usr/libexec/plasma-changeicons ]; then
    /usr/libexec/plasma-changeicons cx-flow || true
  fi
  busctl --user call org.kde.KWin /KWin org.kde.KWin reconfigure >/dev/null 2>&1 || true
  if plasma-apply-wallpaperimage /usr/share/backgrounds/tanux/tanux-flow.png >/dev/null 2>&1; then
    if [ -r /usr/share/plasma/look-and-feel/org.tanux.cx-flow/contents/layouts/org.kde.plasma.desktop-layout.js ]; then
      busctl --user call org.kde.plasmashell /PlasmaShell \
        org.kde.PlasmaShell evaluateScript s "$(cat /usr/share/plasma/look-and-feel/org.tanux.cx-flow/contents/layouts/org.kde.plasma.desktop-layout.js)" || true
    fi
    plasma-apply-wallpaperimage /usr/share/backgrounds/tanux/tanux-flow.png || true
    pkill -x plasma-welcome >/dev/null 2>&1 || true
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

# Rebrand OS identity everywhere (keep VERSION_ID=45 so DNF $releasever stays 45)
if [ -r /usr/share/tanux/release ]; then
  cp /usr/share/tanux/release /etc/tanux-release
  rm -f /etc/os-release
  cp /usr/share/tanux/release /etc/os-release
fi
printf 'tanux\n' > /etc/hostname
printf 'Tanux release {FEDORA_VERSION}\n' > /etc/system-release
printf 'cpe:/o:tanux:tanux:{FEDORA_VERSION}\n' > /etc/system-release-cpe
printf 'Tanux {FEDORA_VERSION}\nKernel \\r on an \\m (\\l)\n\n' > /etc/issue
printf 'Tanux {FEDORA_VERSION}\nKernel \\r on an \\m (\\l)\n\n' > /etc/issue.net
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
