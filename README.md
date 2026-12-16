# Tanux

A custom Linux distribution built on Fedora 45, designed for feature parity with [Tanix](../tanix/) (NixOS).

## ISOs

- **Tanux Everything ISO** (`./scripts/build-iso.sh everything`): Netinstall ISO with GRUB menu for KDE Plasma (Sint/Kiwi), KDEKute (Skue), Hyprland, Security Edition, and Server roles (Minimal, Web/Caddy, Containers/Podman, Database/PostgreSQL), using an embedded `/tanux-repo` RPM repository.
- **Tanux Live Desktop ISO** (`./scripts/build-iso.sh live`): Boots directly into a KDE Plasma live session with Tanux branding, Tanix-ported icon & Plasma themes, and Anaconda Live installer.
- **Tanux Server ISO** (`./scripts/build-iso.sh server`): Text-only server installer offering Minimal (SSH keys only), Web (Caddy), FTP (vsftpd), Containers (Podman), Database (PostgreSQL), and Custom roles with `fail2ban` and nightly automatic updates.

## Build (macOS, Apple Silicon)

Requires [OrbStack](https://orbstack.dev).

```sh
./scripts/setup-builder.sh     # once: creates Fedora OrbStack builder VM
./scripts/build-rpms.sh        # builds all Tanux noarch RPMs into build/tanux-repo
./scripts/check-kickstarts.sh  # generates and validates all Kickstarts
./scripts/build-iso.sh everything
./scripts/build-iso.sh live
./scripts/build-iso.sh server
```

## Layout

| Path | Description |
| --- | --- |
| `assets/` | Option 01 ribbon logo (`tanux-logo.svg`, `tanux-mark.svg`), Plymouth theme, wallpapers, 7 icon themes, Plasma themes/plasmoids, layout scripts, and Hyprland configs |
| `rpm/` | `noarch` RPM specs (`tanux-release`, `tanux-base`, `tanux-branding`, `tanux-desktop-*`, `tanux-server`, `tanux-security`) |
| `installer/` | Single edition table (`editions.py`) and Kickstart/GRUB generator (`build_configs.py`) for Everything, Live Desktop, and Server ISOs |
| `scripts/` | Builder setup, RPM build, Kickstart validation, ISO build, and VM helper scripts |
| `build/` | Generated Kickstarts, local RPM repo, and built ISOs (gitignored) |
