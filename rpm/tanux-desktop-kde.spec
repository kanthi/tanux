Name:           tanux-desktop-kde
Version:        45.0
Release:        22%{?dist}
Summary:        Tanux KDE Plasma desktop profile (CX Flow theme, floating dock, Sint and Kiwi layouts)
License:        MIT
BuildArch:      noarch

Source0:        tanux-layouts.tar.gz

Requires:       tanux-base
Requires:       tanux-branding >= 45.0-27
Requires:       xdg-user-dirs
Requires:       plasma-desktop
Requires:       plasma-nm
Requires:       plasma-pa
Requires:       plasma-workspace
Requires:       aurorae
Requires:       kscreen
Requires:       breeze-gtk
Requires:       kde-gtk-config
Requires:       rsms-inter-fonts
Requires:       google-noto-sans-fonts
Requires:       sddm
Requires:       sddm-breeze
Requires:       konsole
Requires:       dolphin
Requires:       kate
Requires:       ark
Requires:       kcalc
Requires:       spectacle
Requires:       firefox
Requires:       thunderbird
Requires:       elisa-player
Requires:       gwenview
Requires:       neochat
Requires:       merkuro
Requires:       marknote
Requires:       haruna
Requires:       plasma5support
Requires:       kinfocenter
Requires:       plasma-discover
Requires:       plasma-systemmonitor

%description
Tanux Plasma 6 desktop with a global menu, a floating nine-icon dock,
and the applications used by its launchers.

%prep
%setup -q -c -n tanux-layouts

%install
mkdir -p %{buildroot}%{_datadir}/tanux/layouts
mkdir -p %{buildroot}%{_sysconfdir}/xdg
mkdir -p %{buildroot}%{_sysconfdir}/gtk-3.0
mkdir -p %{buildroot}%{_sysconfdir}/gtk-4.0
mkdir -p %{buildroot}%{_sysconfdir}/sddm.conf.d
mkdir -p %{buildroot}%{_datadir}/sddm/themes/breeze

install -Dm0644 assets/layouts/org.tanux.launcher.desktop %{buildroot}%{_datadir}/applications/org.tanux.launcher.desktop
install -m 0644 assets/layouts/toka-layout.js %{buildroot}%{_datadir}/tanux/layouts/
install -m 0644 assets/layouts/sint-layout.js %{buildroot}%{_datadir}/tanux/layouts/
install -m 0644 assets/layouts/kiwi-layout.js %{buildroot}%{_datadir}/tanux/layouts/

cat > %{buildroot}%{_sysconfdir}/xdg/kdeglobals <<'EOF'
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

cat > %{buildroot}%{_sysconfdir}/xdg/plasmarc <<'EOF'
[Theme]
name=cx-flow
EOF

cat > %{buildroot}%{_sysconfdir}/xdg/kwinrc <<'EOF'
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

cat > %{buildroot}%{_sysconfdir}/xdg/breezerc <<'EOF'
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

cat > %{buildroot}%{_sysconfdir}/xdg/kded6rc <<'EOF'
[Module-appmenu]
autoload=true
EOF

cat > %{buildroot}%{_sysconfdir}/xdg/kscreenlockerrc <<'EOF'
[Daemon]
Autolock=false
LockOnResume=false

[Greeter][Wallpaper][org.kde.image][General]
Image=/usr/share/backgrounds/tanux/tanux-flow.png
EOF

cat > %{buildroot}%{_sysconfdir}/xdg/powerdevilrc <<'EOF'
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

cat > %{buildroot}%{_sysconfdir}/xdg/ksplashrc <<'EOF'
[KSplash]
Engine=KSplashQML
Theme=org.tanux.cx-flow
EOF

cat > %{buildroot}%{_sysconfdir}/gtk-3.0/settings.ini <<'EOF'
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

cat > %{buildroot}%{_sysconfdir}/gtk-4.0/settings.ini <<'EOF'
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

cat > %{buildroot}%{_sysconfdir}/sddm.conf.d/tanux-theme.conf <<'EOF'
[Theme]
Current=breeze
CursorTheme=breeze_cursors
EOF

cat > %{buildroot}%{_datadir}/sddm/themes/breeze/theme.conf.user <<'EOF'
[General]
type=image
color=#111215
background=/usr/share/backgrounds/tanux/tanux-flow.png
EOF

install -Dm0755 assets/layouts/tanux-projects-icon.sh %{buildroot}%{_libexecdir}/tanux-projects-icon
mkdir -p %{buildroot}%{_sysconfdir}/xdg/autostart
cat > %{buildroot}%{_sysconfdir}/xdg/autostart/tanux-projects-icon.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Tanux Projects Folder Icon
Exec=%{_libexecdir}/tanux-projects-icon
OnlyShowIn=KDE;
EOF

%files
%{_datadir}/applications/org.tanux.launcher.desktop
%{_libexecdir}/tanux-projects-icon
%{_sysconfdir}/xdg/autostart/tanux-projects-icon.desktop
%{_datadir}/tanux/layouts/toka-layout.js
%{_datadir}/tanux/layouts/sint-layout.js
%{_datadir}/tanux/layouts/kiwi-layout.js
%config(noreplace) %{_sysconfdir}/xdg/kdeglobals
%config(noreplace) %{_sysconfdir}/xdg/plasmarc
%config(noreplace) %{_sysconfdir}/xdg/kwinrc
%config(noreplace) %{_sysconfdir}/xdg/breezerc
%config(noreplace) %{_sysconfdir}/xdg/kded6rc
%config(noreplace) %{_sysconfdir}/xdg/kscreenlockerrc
%config(noreplace) %{_sysconfdir}/xdg/powerdevilrc
%config(noreplace) %{_sysconfdir}/xdg/ksplashrc
%config(noreplace) %{_sysconfdir}/gtk-3.0/settings.ini
%config(noreplace) %{_sysconfdir}/gtk-4.0/settings.ini
%config(noreplace) %{_sysconfdir}/sddm.conf.d/tanux-theme.conf
%config(noreplace) %{_datadir}/sddm/themes/breeze/theme.conf.user
