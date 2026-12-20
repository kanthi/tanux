Name:           tanux-desktop-kde
Version:        45.0
Release:        5%{?dist}
Summary:        Tanux KDE Plasma desktop profile (CX Dimensional icons, Sint and Kiwi layouts)
License:        MIT
BuildArch:      noarch

Source0:        tanux-layouts.tar.gz

Requires:       tanux-base
Requires:       tanux-branding >= 45.0-6
Requires:       plasma-desktop
Requires:       plasma-nm
Requires:       plasma-pa
Requires:       plasma-workspace
Requires:       libglvnd-gles
Requires:       mesa-dri-drivers
Requires:       sddm
Requires:       sddm-breeze
Requires:       sddm-wayland-plasma
Requires:       konsole
Requires:       dolphin
Requires:       kate
Requires:       ark
Requires:       spectacle
Requires:       firefox

%description
Tanux KDE Plasma desktop profile with top menu bar and bottom dock (Sint default)
and Kiwi layout script available in /usr/share/tanux/layouts.

%prep
%setup -q -c -n tanux-layouts

%install
mkdir -p %{buildroot}%{_datadir}/tanux/layouts
mkdir -p %{buildroot}%{_sysconfdir}/xdg/autostart
mkdir -p %{buildroot}%{_libexecdir}
install -m 0644 assets/layouts/sint-layout.js %{buildroot}%{_datadir}/tanux/layouts/
install -m 0644 assets/layouts/kiwi-layout.js %{buildroot}%{_datadir}/tanux/layouts/

cat > %{buildroot}%{_sysconfdir}/xdg/kdeglobals <<'EOF'
[General]
ColorScheme=BreezeDark

[Icons]
Theme=cx-dimensional
EOF

cat > %{buildroot}%{_libexecdir}/tanux-plasma-setup <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
stamp="${XDG_STATE_HOME:-$HOME/.local/state}/tanux/plasma-setup-done"
[ -e "$stamp" ] && exit 0

for _ in $(seq 1 30); do
  sleep 2
  if plasma-apply-wallpaperimage /usr/share/backgrounds/tanux/arctic-aurora.jpg >/dev/null 2>&1; then
    plasma-apply-colorscheme BreezeDark || true
    plasma-apply-desktoptheme tanix-sint || true
    /usr/libexec/plasma-changeicons cx-dimensional || true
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
exit 1
EOF
chmod 0755 %{buildroot}%{_libexecdir}/tanux-plasma-setup

cat > %{buildroot}%{_sysconfdir}/xdg/autostart/tanux-plasma-setup.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Tanux Plasma Setup
Exec=/usr/libexec/tanux-plasma-setup
OnlyShowIn=KDE;
NoDisplay=true
X-KDE-autostart-phase=2
EOF

%files
%{_datadir}/tanux/layouts/sint-layout.js
%{_datadir}/tanux/layouts/kiwi-layout.js
%{_libexecdir}/tanux-plasma-setup
%{_sysconfdir}/xdg/autostart/tanux-plasma-setup.desktop
%config(noreplace) %{_sysconfdir}/xdg/kdeglobals
