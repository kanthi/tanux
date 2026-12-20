<p align="center">
  <img src="assets/tanux-logo.svg" alt="Tanux Aperture" width="180" />
</p>

<h1 align="center">Tanux</h1>

<p align="center">
  A custom Linux distribution built on Fedora 45, designed for feature parity with <a href="../tanix/">Tanix</a> (NixOS).
</p>

## Branding & Look

Tanux uses the **Tanux Aperture** mark — an isometric hexagonal aperture in teal and deep ocean gradients — across Plymouth boot splash, system icon, KDE Plasma (Sint, Kiwi, and KDEKute/Skue), Hyprland, and wallpapers.

| Aperture Logo | Aperture Mark |
| :---: | :---: |
| <img src="assets/tanux-logo.svg" alt="Tanux Aperture Logo" width="128" /> | <img src="assets/tanux-mark.svg" alt="Tanux Aperture Mark" width="64" /> |

- **Palette:** Mint `#C8FFEC`, Seafoam `#5ACEB5`, Teal `#299E9C`, Deep Ocean `#12394F`.
- **Desktops:** KDE Plasma (CX Dimensional icons, Sint and Kiwi layouts), KDEKute (Skue icons), Hyprland, Security Edition, and Server presets.

### CX Dimensional

**CX Dimensional** is the default icon theme for KDE Plasma, the Live Desktop, and the x86_64 Everything boot menu. The branding RPM includes [the theme](assets/icons/cx-dimensional/index.theme) alongside CX Modern.

The theme uses scalable SVGs with transparent backgrounds. Front-facing miniatures, leather folders and paper documents share the set with standalone symbols adapted from CX Modern. Missing names fall back to CX Modern, Breeze and hicolor.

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
| `assets/` | Tanux Aperture logo (`tanux-logo.svg`, `tanux-mark.svg`), Plymouth theme, wallpapers, icon themes, Plasma themes/plasmoids, layout scripts, and Hyprland configs |
| `rpm/` | `noarch` RPM specs (`tanux-release`, `tanux-base`, `tanux-branding`, `tanux-desktop-*`, `tanux-server`, `tanux-security`) |
| `installer/` | Single edition table (`editions.py`) and Kickstart/GRUB generator (`build_configs.py`) for Everything, Live Desktop, and Server ISOs |
| `scripts/` | Builder setup, RPM build, Kickstart validation, ISO build, and VM helper scripts |
| `build/` | Generated Kickstarts, local RPM repo, and built ISOs (gitignored) |

## CX Dimensional boot menu (x86_64)

The x86_64 Everything builds in the ISO script and GitHub Actions use this menu automatically.
To build it separately after preparing the RPM repository and Kickstarts, run
the following from the repository root inside a Fedora build environment
with librsvg2-tools, xorriso and isomd5sum installed.

```sh
./scripts/cx-boot.sh build/upstream/Fedora-Everything-netinst-x86_64-45.iso build/tanux-cx-dimensional.iso
```

This Everything installer waits for an edition selection. GRUB uses 48 px
renders of the CX Dimensional SVGs. KDE Workstation uses the SVG theme directly
with the Sint layout.
