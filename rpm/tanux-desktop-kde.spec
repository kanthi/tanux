Name:           tanux-desktop-kde
Version:        45.0
Release:        6%{?dist}
Summary:        Tanux KDE Plasma desktop profile (CX-Skeu Squared icons, Sint and Kiwi layouts)
License:        MIT
BuildArch:      noarch

Source0:        tanux-layouts.tar.gz

Requires:       tanux-base
Requires:       tanux-branding >= 45.0-7
Requires:       plasma-desktop
Requires:       plasma-nm
Requires:       plasma-pa
Requires:       plasma-workspace
Requires:       sddm
Requires:       sddm-breeze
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
mkdir -p %{buildroot}%{_sysconfdir}/xdg
install -m 0644 assets/layouts/sint-layout.js %{buildroot}%{_datadir}/tanux/layouts/
install -m 0644 assets/layouts/kiwi-layout.js %{buildroot}%{_datadir}/tanux/layouts/

cat > %{buildroot}%{_sysconfdir}/xdg/kdeglobals <<'EOF'
[General]
ColorScheme=CXSkeuDark

[Icons]
Theme=cx-skue-sqared-dark

[KDE]
LookAndFeelPackage=org.tanux.cx-skue-sqared-dark
EOF

cat > %{buildroot}%{_sysconfdir}/xdg/plasmarc <<'EOF'
[Theme]
name=cx-skeu-dark
EOF

%files
%{_datadir}/tanux/layouts/sint-layout.js
%{_datadir}/tanux/layouts/kiwi-layout.js
%config(noreplace) %{_sysconfdir}/xdg/kdeglobals
%config(noreplace) %{_sysconfdir}/xdg/plasmarc
