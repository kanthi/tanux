Name:           tanux-branding
Version:        45.0
Release:        16%{?dist}
Summary:        Tanux logo, Plymouth splash, wallpapers, icon themes, Plasma themes, and Aurorae window decorations
License:        MIT
BuildArch:      noarch

Source0:        tanux-assets.tar.gz
BuildRequires:  librsvg2-tools
Requires:       plymouth-plugin-script

%description
Complete Tanux visual identity: Tanux Aperture logo, Plymouth boot splash,
photographic wallpapers, icon and Plasma desktop themes from Tanix and
Tanux, and Plasma widgets.

%prep
%setup -q -c -n tanux-assets

%build
rsvg-convert -w 192 -h 192 assets/tanux-logo.svg -o assets/plymouth/tanux-logo.png

for asset in spinner progress-fill progress-track tanux-watermark; do
    rsvg-convert "assets/plymouth/$asset.svg" -o "assets/plymouth/$asset.png"
done

%install
mkdir -p %{buildroot}%{_datadir}/pixmaps
mkdir -p %{buildroot}%{_datadir}/icons
mkdir -p %{buildroot}%{_datadir}/backgrounds/tanux
mkdir -p %{buildroot}%{_datadir}/plymouth/themes/tanux
mkdir -p %{buildroot}%{_datadir}/plasma
mkdir -p %{buildroot}%{_datadir}/aurorae/themes

install -m 0644 assets/tanux-logo.svg %{buildroot}%{_datadir}/pixmaps/tanux-logo.svg
install -m 0644 assets/tanux-mark.svg %{buildroot}%{_datadir}/pixmaps/tanux-mark.svg
install -m 0644 assets/plymouth/tanux.plymouth %{buildroot}%{_datadir}/plymouth/themes/tanux/
install -m 0644 assets/plymouth/tanux.script %{buildroot}%{_datadir}/plymouth/themes/tanux/
install -m 0644 assets/plymouth/*.png %{buildroot}%{_datadir}/plymouth/themes/tanux/

cp -a assets/wallpapers/* %{buildroot}%{_datadir}/backgrounds/tanux/
install -Dm0644 assets/tanux-logo.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/tanux-logo.svg
cp -a assets/icons/* %{buildroot}%{_datadir}/icons/
cp -a assets/plasma/* %{buildroot}%{_datadir}/plasma/
splash=assets/plasma/look-and-feel/org.tanux.cx-skeu-dark/contents/splash
for theme in %{buildroot}%{_datadir}/plasma/look-and-feel/org.tanux.*/contents; do
    mkdir -p "$theme/splash/images"
    install -m 0644 "$splash/Splash.qml" "$theme/splash/"
    install -m 0644 assets/tanux-logo.svg assets/plymouth/spinner.svg assets/plymouth/tanux-watermark.svg "$theme/splash/images/"
done
cp -a assets/aurorae/themes/* %{buildroot}%{_datadir}/aurorae/themes/
install -Dm0644 assets/plasma/desktoptheme/cx-skeu-light/colors %{buildroot}%{_datadir}/color-schemes/CXSkeuLight.colors
install -Dm0644 assets/plasma/desktoptheme/cx-skeu-dark/colors %{buildroot}%{_datadir}/color-schemes/CXSkeuDark.colors
install -Dm0644 assets/plasma/desktoptheme/agy-toka-light/colors %{buildroot}%{_datadir}/color-schemes/AgyTokaLight.colors
install -Dm0644 assets/plasma/desktoptheme/agy-toka-dark/colors %{buildroot}%{_datadir}/color-schemes/AgyTokaDark.colors

%files
%{_datadir}/pixmaps/tanux-logo.svg
%{_datadir}/pixmaps/tanux-mark.svg
%{_datadir}/plymouth/themes/tanux/
%{_datadir}/backgrounds/tanux/
%{_datadir}/icons/hicolor/scalable/apps/tanux-logo.svg
%{_datadir}/icons/agy-*
%{_datadir}/icons/cx-*
%{_datadir}/icons/tanix-*
%{_datadir}/icons/b2f
%{_datadir}/plasma/*
%{_datadir}/aurorae/themes/*
%{_datadir}/color-schemes/CXSkeuLight.colors
%{_datadir}/color-schemes/CXSkeuDark.colors
%{_datadir}/color-schemes/AgyTokaLight.colors
%{_datadir}/color-schemes/AgyTokaDark.colors
