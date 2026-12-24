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
- **Desktops:** KDE Plasma (CX Simple icons, Sint and Kiwi layouts), KDEKute (Skue icons), Hyprland, Security Edition, and Server presets.

### CX Dimensional

**CX Dimensional** is used by the x86_64 Everything boot menu. The branding RPM includes [the theme](assets/icons/cx-dimensional/index.theme) alongside CX Modern.

The theme uses scalable SVGs with transparent backgrounds. Front-facing miniatures, leather folders and paper documents share the set with standalone symbols adapted from CX Modern. Missing names fall back to CX Modern, Breeze and hicolor.

### CX Simple

New KDE profiles and the live session start in **CX Simple Dark**. Select **CX Simple Light** under Global Theme to switch the palette, Plasma style and icons together.

Choose **CX Simple Light** or **CX Simple Dark** in Plasma’s Global Theme settings to pair the icon set with Breeze colors and the Tanux startup splash. To switch icons alone, select **CX Simple** or **CX Simple Dark** under Icons. The [light](assets/icons/cx-simple/index.theme) and [dark](assets/icons/cx-simple-dark/index.theme) variants use the same names, with compact symbols for toolbars and status indicators.

### CX-Skeu

In Plasma 6, open **System Settings → Colors & Themes → Global Theme** and choose **CX-Skeu Light** or **CX-Skeu Dark**. Each preset selects the matching SVG icons, Plasma style and application colors. Both preserve your existing panel layout and wallpaper.

The [light](assets/icons/cx-skeu-light/index.theme) and [dark](assets/icons/cx-skeu-dark/index.theme) icons can also be selected separately under **Icons**. Launchers use instrument and stationery shapes. Small toolbar and status icons use the KDE color scheme. Missing icons fall back to CX Modern, Breeze and hicolor.

### CX-Skeu Squared

Select **CX-Skeu Squared Light** or **CX-Skeu Squared Dark** in Global Theme for rounded-square launchers, devices, categories and places. The presets share CX-Skeu’s panel styles, application colors, compact controls and tray symbols. The installed icon theme IDs are `cx-skue-sqared-light` and `cx-skue-sqared-dark`.

## ISOs

- **Tanux Everything ISO** (`./scripts/build-iso.sh everything`): Netinstall ISO with GRUB menu for KDE Plasma (Sint/Kiwi), KDEKute (Skue), Hyprland, Security Edition, and Server roles (Minimal, Web/Caddy, Containers/Podman, Database/PostgreSQL), using an embedded `/tanux-repo` RPM repository.
- **Tanux Live Desktop ISO** (`./scripts/build-iso.sh live`): Boots directly into a KDE Plasma live session with Tanux branding, CX Simple Dark, and Anaconda Live installer.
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
renders of the CX Dimensional SVGs. KDE Workstation uses CX Simple
with the Sint layout.

## CI, Mirroring & Releases

GitHub (`github.com/kanthi/tanux`) is the source of truth; GitLab (`gitlab.com/kanthi/tanux`) acts as the mirror and hosts ISOs larger than **1.5 GB** via the Generic Package Registry (5 GB single-file limit, no `.part-*` splitting).

| Artifact | Size | Built On | Published To |
| --- | --- | --- | --- |
| Everything & Server netinst ISOs | ≤ 1.5 GB | GitHub Actions (`.github/workflows/build-iso.yml`) | GitHub Releases |
| Any ISO exceeding 1.5 GB (e.g., Live KDE) | > 1.5 GB | GitLab CI (`.gitlab-ci.yml`) or routed from GitHub Actions | [GitLab Releases](https://gitlab.com/kanthi/tanux/-/releases) (Generic Package Registry) |

### Mirroring & Auth
- `.github/workflows/sync-gitlab.yml` mirrors pushes to `main` and all tags from GitHub to GitLab using the `GITLAB_TOKEN` GitHub Actions secret.
- `GITLAB_TOKEN` is a **Project Access Token** scoped to `kanthi/tanux` (`Maintainer` role, `api` and `write_repository` scopes).
- GitLab's `main` branch protection has `allow_force_push: false`. Fast-forward pushes mirror normally; if `main` is ever force-pushed or rebased on GitHub, enable **Allow force push** in GitLab [Protected Branches settings](https://gitlab.com/kanthi/tanux/-/settings/repository#js-protected-branches-settings).

### Live KDE ISO on GitLab CI
- `.gitlab-ci.yml` is manual-only (triggered via **GitLab UI → Pipelines → Run pipeline**); automatic tag/API triggers are disabled to avoid burning CI minutes on mirrors or releases.
- The Live KDE ISO includes the full Tanux rebrand: Aperture Plymouth splash (`plymouth-plugin-script` + initrd rebuild), `BreezeDark` default colors, `cx-simple-dark` icons, Breeze Plasma desktop theme, `arctic-aurora.jpg` wallpaper, and the Sint top bar + floating dock.
- `livemedia-creator --no-virt` requires loop-device access (privileged Docker runner). If GitLab shared runners block loop mounts, attach a privileged self-hosted runner (e.g., on `ubulabs`) in [CI/CD Runner settings](https://gitlab.com/kanthi/tanux/-/settings/ci_cd#js-runners-settings).
- Trigger builds at [GitLab Pipelines](https://gitlab.com/kanthi/tanux/-/pipelines/new).
