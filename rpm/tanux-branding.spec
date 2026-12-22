Name:           tanux-branding
Version:        45.0
Release:        7%{?dist}
Summary:        Tanux logo, Plymouth splash, wallpapers, icon themes, and Plasma themes
License:        MIT
BuildArch:      noarch

Source0:        tanux-assets.tar.gz
BuildRequires:  librsvg2-tools

%description
Complete Tanux visual identity: Tanux Aperture logo, Plymouth boot splash,
photographic wallpapers, icon and Plasma desktop themes from Tanix and
Tanux, and Plasma widgets.

%prep
%setup -q -c -n tanux-assets

%build
rsvg-convert -w 192 -h 192 assets/tanux-logo.svg -o assets/plymouth/tanux-logo.png

%install
mkdir -p %{buildroot}%{_datadir}/pixmaps
mkdir -p %{buildroot}%{_datadir}/icons
mkdir -p %{buildroot}%{_datadir}/backgrounds/tanux
mkdir -p %{buildroot}%{_datadir}/plymouth/themes/tanux
mkdir -p %{buildroot}%{_datadir}/plasma

install -m 0644 assets/tanux-logo.svg %{buildroot}%{_datadir}/pixmaps/tanux-logo.svg
install -m 0644 assets/tanux-mark.svg %{buildroot}%{_datadir}/pixmaps/tanux-mark.svg
install -m 0644 assets/plymouth/tanux.plymouth %{buildroot}%{_datadir}/plymouth/themes/tanux/
install -m 0644 assets/plymouth/tanux.script %{buildroot}%{_datadir}/plymouth/themes/tanux/
install -m 0644 assets/plymouth/tanux-logo.png %{buildroot}%{_datadir}/plymouth/themes/tanux/

cp -a assets/wallpapers/* %{buildroot}%{_datadir}/backgrounds/tanux/
install -Dm0644 assets/tanux-logo.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/tanux-logo.svg
cp -a assets/icons/* %{buildroot}%{_datadir}/icons/
cp -a assets/plasma/* %{buildroot}%{_datadir}/plasma/
install -Dm0644 assets/plasma/desktoptheme/cx-skeu-light/colors %{buildroot}%{_datadir}/color-schemes/CXSkeuLight.colors
install -Dm0644 assets/plasma/desktoptheme/cx-skeu-dark/colors %{buildroot}%{_datadir}/color-schemes/CXSkeuDark.colors

%files
%{_datadir}/pixmaps/tanux-logo.svg
%{_datadir}/pixmaps/tanux-mark.svg
%{_datadir}/plymouth/themes/tanux/
%{_datadir}/backgrounds/tanux/
%{_datadir}/icons/hicolor/scalable/apps/tanux-logo.svg
%{_datadir}/icons/cx-*
%{_datadir}/icons/tanix-*
%{_datadir}/icons/b2f
%{_datadir}/plasma/*
%{_datadir}/color-schemes/CXSkeuLight.colors
%{_datadir}/color-schemes/CXSkeuDark.colors
