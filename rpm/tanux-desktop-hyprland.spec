Name:           tanux-desktop-hyprland
Version:        45.0
Release:        1%{?dist}
Summary:        Tanux Hyprland Wayland desktop profile
License:        MIT
BuildArch:      noarch

Source0:        tanux-hyprland.tar.gz

Requires:       tanux-base
Requires:       tanux-branding
Requires:       hyprland
Requires:       waybar
Requires:       mako
Requires:       wofi
Requires:       kitty
Requires:       grim
Requires:       slurp
Requires:       wl-clipboard
Requires:       sddm

%description
Tanux Hyprland Wayland compositor profile with preconfigured Waybar, Mako,
Hyprlock, and Hypridle defaults ported from Tanix.

%prep
%setup -q -c -n tanux-hyprland

%install
mkdir -p %{buildroot}%{_sysconfdir}/skel/.config/hypr
mkdir -p %{buildroot}%{_sysconfdir}/skel/.config/waybar
mkdir -p %{buildroot}%{_sysconfdir}/skel/.config/mako

install -m 0644 assets/hyprland/hyprland.conf %{buildroot}%{_sysconfdir}/skel/.config/hypr/
install -m 0644 assets/hyprland/hypridle.conf %{buildroot}%{_sysconfdir}/skel/.config/hypr/
install -m 0644 assets/hyprland/hyprlock.conf %{buildroot}%{_sysconfdir}/skel/.config/hypr/
install -m 0644 assets/hyprland/waybar.jsonc %{buildroot}%{_sysconfdir}/skel/.config/waybar/config.jsonc
install -m 0644 assets/hyprland/waybar.css %{buildroot}%{_sysconfdir}/skel/.config/waybar/style.css
install -m 0644 assets/hyprland/mako.conf %{buildroot}%{_sysconfdir}/skel/.config/mako/config

%files
%config(noreplace) %{_sysconfdir}/skel/.config/hypr/*
%config(noreplace) %{_sysconfdir}/skel/.config/waybar/*
%config(noreplace) %{_sysconfdir}/skel/.config/mako/*
