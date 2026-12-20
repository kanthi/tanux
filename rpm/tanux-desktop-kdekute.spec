Name:           tanux-desktop-kdekute
Version:        45.0
Release:        2%{?dist}
Summary:        Tanux KDEKute minimal KDE profile (Cutefish/macOS layout + Skue icons)
License:        MIT
BuildArch:      noarch

Source0:        tanux-layouts.tar.gz

Requires:       tanux-base
Requires:       tanux-branding
Requires:       plasma-desktop
Requires:       plasma-nm
Requires:       plasma-pa
Requires:       libglvnd-gles
Requires:       mesa-dri-drivers
Requires:       sddm
Requires:       sddm-wayland-plasma
Requires:       konsole
Requires:       dolphin

%description
Minimal KDE Plasma desktop arranged in a Cutefish/macOS-style layout with
Skue icons.

%prep
%setup -q -c -n tanux-layouts

%install
mkdir -p %{buildroot}%{_datadir}/tanux/layouts
install -m 0644 assets/layouts/kdekute-layout.js %{buildroot}%{_datadir}/tanux/layouts/

%files
%{_datadir}/tanux/layouts/kdekute-layout.js
