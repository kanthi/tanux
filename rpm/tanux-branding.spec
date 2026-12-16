Name:           tanux-branding
Version:        45.0
Release:        1%{?dist}
Summary:        Tanux logo, Plymouth splash, wallpapers, icon themes, and Plasma themes
License:        MIT
BuildArch:      noarch

Source0:        tanux-assets.tar.gz
BuildRequires:  librsvg2-tools

%description
Complete Tanux visual identity: Option 01 ribbon logo, Plymouth boot splash,
photographic wallpapers, all 7 icon themes ported from Tanix, and Plasma
desktop themes and plasmoids.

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
cp -a assets/icons/* %{buildroot}%{_datadir}/icons/
cp -a assets/plasma/* %{buildroot}%{_datadir}/plasma/

%files
%{_datadir}/pixmaps/tanux-logo.svg
%{_datadir}/pixmaps/tanux-mark.svg
%{_datadir}/plymouth/themes/tanux/
%{_datadir}/backgrounds/tanux/
%{_datadir}/icons/*
%{_datadir}/plasma/*
