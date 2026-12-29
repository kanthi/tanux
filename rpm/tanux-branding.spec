Name:           tanux-branding
Version:        45.0
Release:        27%{?dist}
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
rsvg-convert assets/wallpapers/tanux-flow.svg -o assets/wallpapers/tanux-flow.png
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
# Retain both desktop ID spellings when the source tree was built on macOS.
for theme in %{buildroot}%{_datadir}/icons/*; do
    [ -f "$theme/index.theme" ] || continue
    for size in scalable 16x16 22x22; do
        for suffix in .svg -symbolic.svg; do
            dir="$theme/$size/apps"
            # Some themes ship the lowercase master. Never replace an original.
            for pair in "Alacritty alacritty" "org.gnome.Clocks org.gnome.clocks"; do
                upper=${pair% *}$suffix
                lower=${pair#* }$suffix
                if [ ! -e "$dir/$lower" ]; then
                    ln -s "$upper" "$dir/$lower"
                elif [ ! -e "$dir/$upper" ]; then
                    ln -s "$lower" "$dir/$upper"
                fi
            done
        done
    done
done
cp -a assets/plasma/* %{buildroot}%{_datadir}/plasma/
splash=assets/plasma/look-and-feel/org.tanux.cx-skeu-dark/contents/splash
for theme in %{buildroot}%{_datadir}/plasma/look-and-feel/org.tanux.*/contents; do
    case "$theme" in
        */org.tanux.cx-frost-*/contents|*/org.tanux.ag-*/contents|*/org.tanux.cx-flow*/contents|*/org.tanux.cx-dark/contents|*/org.tanux.cx-light/contents|*/org.tanux.cx-transparent/contents) continue ;;
    esac
    mkdir -p "$theme/splash/images"
    install -m 0644 "$splash/Splash.qml" "$theme/splash/"
    install -m 0644 assets/tanux-logo.svg assets/plymouth/spinner.svg assets/plymouth/tanux-watermark.svg "$theme/splash/images/"
done
cp -a assets/aurorae/themes/* %{buildroot}%{_datadir}/aurorae/themes/
install -Dm0644 assets/plasma/desktoptheme/cx-skeu-light/colors %{buildroot}%{_datadir}/color-schemes/CXSkeuLight.colors
install -Dm0644 assets/plasma/desktoptheme/cx-skeu-dark/colors %{buildroot}%{_datadir}/color-schemes/CXSkeuDark.colors
install -Dm0644 assets/plasma/desktoptheme/cx-frost-light/colors %{buildroot}%{_datadir}/color-schemes/CXFrostLight.colors
install -Dm0644 assets/plasma/desktoptheme/cx-frost-mono-light/colors %{buildroot}%{_datadir}/color-schemes/CXFrostMonoLight.colors
install -Dm0644 assets/plasma/desktoptheme/cx-frost-dark/colors %{buildroot}%{_datadir}/color-schemes/CXFrostDark.colors
install -Dm0644 assets/plasma/desktoptheme/cx-frost-mono-dark/colors %{buildroot}%{_datadir}/color-schemes/CXFrostMonoDark.colors
install -Dm0644 assets/plasma/desktoptheme/agy-toka-light/colors %{buildroot}%{_datadir}/color-schemes/AgyTokaLight.colors
install -Dm0644 assets/plasma/desktoptheme/agy-toka-dark/colors %{buildroot}%{_datadir}/color-schemes/AgyTokaDark.colors
install -Dm0644 assets/plasma/desktoptheme/ag-dark/colors %{buildroot}%{_datadir}/color-schemes/AGDark.colors
install -Dm0644 assets/plasma/desktoptheme/cx-dark/colors %{buildroot}%{_datadir}/color-schemes/CXDark.colors
install -Dm0644 assets/plasma/desktoptheme/cx-flow/colors %{buildroot}%{_datadir}/color-schemes/CXFlow.colors
install -Dm0644 assets/plasma/desktoptheme/cx-light/colors %{buildroot}%{_datadir}/color-schemes/CXLight.colors
install -Dm0644 assets/plasma/desktoptheme/cx-transparent/colors %{buildroot}%{_datadir}/color-schemes/CXTransparent.colors
install -Dm0644 assets/plasma/desktoptheme/ag-light/colors %{buildroot}%{_datadir}/color-schemes/AGLight.colors
install -Dm0644 assets/plasma/desktoptheme/ag-glass/colors %{buildroot}%{_datadir}/color-schemes/AGGlass.colors

%files
%{_datadir}/pixmaps/tanux-logo.svg
%{_datadir}/pixmaps/tanux-mark.svg
%{_datadir}/plymouth/themes/tanux/
%{_datadir}/backgrounds/tanux/
%{_datadir}/icons/hicolor/scalable/apps/tanux-logo.svg
%{_datadir}/icons/ag-*
%{_datadir}/icons/agy-*
%{_datadir}/icons/cx-*
%{_datadir}/icons/tanix-*
%{_datadir}/icons/b2f*
%{_datadir}/plasma/*
%{_datadir}/aurorae/themes/*
%{_datadir}/color-schemes/CXSkeuLight.colors
%{_datadir}/color-schemes/CXSkeuDark.colors
%{_datadir}/color-schemes/CXFrostLight.colors
%{_datadir}/color-schemes/CXFrostMonoLight.colors
%{_datadir}/color-schemes/CXFrostDark.colors
%{_datadir}/color-schemes/CXFrostMonoDark.colors
%{_datadir}/color-schemes/AgyTokaLight.colors
%{_datadir}/color-schemes/AgyTokaDark.colors
%{_datadir}/color-schemes/AGDark.colors
%{_datadir}/color-schemes/CXDark.colors
%{_datadir}/color-schemes/CXFlow.colors
%{_datadir}/color-schemes/CXLight.colors
%{_datadir}/color-schemes/CXTransparent.colors
%{_datadir}/color-schemes/AGLight.colors
%{_datadir}/color-schemes/AGGlass.colors
