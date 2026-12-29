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
- **Desktops:** KDE Plasma (CX Flow, Sint and Kiwi layouts), KDEKute (Skue icons), Hyprland, Security Edition, and Server presets.

### CX Flow

The default for new KDE profiles and live sessions is **CX Flow · Frosted Glass**. The top bar combines the Tanux system menu, active application, Plasma global menu, tray, search, quick settings and clock. Applications that export menus to Plasma show their menus in the bar. Others retain their own menus.

Choose **Liquid Glass** or **Solid Dark** in System Settings → Colors & Themes → Plasma Style to change only the panels. Liquid Glass uses a brighter rim and a clearer tint. Blur depends on the compositor. These Plasma styles do not distort the wallpaper. For the nine-app dock, select the CX Flow global theme and apply its desktop layout. Applying the layout replaces existing panels.

Run `node scripts/cx_flow/build.cjs` to regenerate the SVG theme from the extended CX-B2F Dark catalog, then `python3 scripts/cx_flow/check.py` to verify it. Add `--pack` to create archives in `build/cx-flow` with rsvg-convert or @resvg/resvg-js. Extract the icon archive under `~/.local/share/icons/`. The full archive follows the Tanux RPM layout under `/usr/share/` and requires the Plasma dependencies in `rpm/tanux-desktop-kde.spec`.

### Icon coverage

The shared [icon catalog](assets/icons) defines 9,154 SVG paths across 30 directories. This count includes size variants, symbolic icons and relative aliases within each theme. The branding RPM adds 12 case-sensitive aliases for Alacritty and GNOME Clocks on Linux.

Run `python3 scripts/icon_parity.py --check` to verify the catalog, SVGs, symbolic colors, links and distinct desktop and panel states. To fill missing paths after changing the CX Frost reference catalog, run `python3 scripts/icon_parity.py` and review the generated artwork. The script also refreshes selected app mappings, file symbols and panel states.

### CX-B2F

[CX-B2F Light](assets/icons/cx-b2f/index.theme) and [CX-B2F Dark](assets/icons/cx-b2f-dark/index.theme) use graphite, brushed steel and polished enamel. Both keep the [12 original drawings](scripts/cx_b2f/masters) intact and provide adaptive panel symbols, distinct Dolphin folders and dedicated artwork for 30 more applications, including Krita, digiKam, Kdenlive, KMail and Thunderbird. Each has a separate panel symbol for small sizes.

Run `python3 scripts/cx_b2f/build.py` to regenerate both themes. Run `python3 scripts/cx_b2f/build.py --check --pack` to verify the artwork, index and links and write two Linux archives under `build/cx-b2f/`. Each archive includes 9,871 icon paths. Extract either archive into `~/.local/share/icons/` and choose the theme in **System Settings → Colors & Themes → Icons**.

The matching wallpapers use the graphite Tanux mark in the lower right. Each JPEG is 3840 × 2160.

| Collection | Light | Dark |
| --- | --- | --- |
| Foil | [Brushed silver](assets/wallpapers/tanux-b2f-foil-light.jpg) | [Graphite](assets/wallpapers/tanux-b2f-foil-dark.jpg) |
| Alpine | [Dawn](assets/wallpapers/tanux-b2f-alpine-light.jpg) | [Moonlight](assets/wallpapers/tanux-b2f-alpine-dark.jpg) |

### CX Dimensional

**CX Dimensional** is used by the x86_64 Everything boot menu. The branding RPM includes [the theme](assets/icons/cx-dimensional/index.theme) alongside CX Modern.

The theme uses scalable SVGs with transparent backgrounds. Front-facing miniatures, leather folders and paper documents share the set with standalone symbols adapted from CX Modern. Missing names fall back to CX Modern, Breeze and hicolor.

### CX Simple


Choose **CX Simple Light** or **CX Simple Dark** in Plasma’s Global Theme settings to pair the icon set with Breeze colors and the Tanux startup splash. To switch icons alone, select **CX Simple** or **CX Simple Dark** under Icons. The [light](assets/icons/cx-simple/index.theme) and [dark](assets/icons/cx-simple-dark/index.theme) variants use the same names, with compact symbols for toolbars and status indicators.

### CX Frost

**CX Frost** comes in Light, Dark, Monochrome Light and Monochrome Dark. Borderless translucent SVG tiles let the wallpaper show through. The dock and widgets use the same soft edges and keep an opaque fallback. Dolphin folders have distinct badges in all four editions.

The Tanux branding RPM includes all four variants. To install them separately on Plasma 6 with Breeze, extract `build/cx-frost-kde.tar.gz` into `${XDG_DATA_HOME:-$HOME/.local/share}`, preserving symbolic links.

Choose **System Settings → Colors & Themes → Global Theme** for matching icons, Plasma style, colors and startup screen. Leave **Desktop layout** unchecked to keep your panels. Selecting it replaces the panel layout with a compact floating dock on the left and a tray and clock at the top right. For icons alone, use **Colors & Themes → Icons**.

To regenerate the four variants and validate the archive, run these commands from the repository root with Python 3.12+ and Node.js. Frost extends the CX Splash icon inventory with additional launchers, tray states, small icons and 32 px controls. The archive check compares every variant against the combined SVG paths of the other Tanux themes, including case-sensitive Linux aliases.

```sh
python3 scripts/splash/frost.py
node scripts/splash/test-dock.js assets/plasma/look-and-feel/org.tanux.cx-frost-light/contents/layouts/org.kde.plasma.desktop-layout.js cx-frost
```

### CX Splash

**CX Splash** comes in Light, Dark, Monochrome Light and Monochrome Dark. Each includes a matching icon set, Plasma style, color scheme and Tanux startup screen. The monochrome variants use silver and graphite shading. All four cover the CX Simple paths and add the Apps grid and extra launchers. See the [icon design notes](scripts/splash/DESIGN.md).

In Plasma 6, choose a variant in **System Settings → Colors & Themes → Global Theme**. Select **Desktop layout** to replace the panel layout with a floating left dock and a separate top-right tray and clock. The dock pins available apps in reference order and skips missing applications. Leave the layout unchecked to preserve existing panels. For icons alone, use **Colors & Themes → Icons**.

The Tanux branding RPM includes all four variants. For standalone installation, extract `build/cx-splash-kde.tar.gz` into `${XDG_DATA_HOME:-$HOME/.local/share}` on a Plasma 6 system with Breeze. Preserve symbolic links during extraction.

Rebuild the artwork and verify the archive from the repository root with Python 3.12+ and Node.js.

```sh
python3 scripts/splash/build.py
node scripts/splash/test-dock.js
python3 scripts/splash/package.py
```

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
- The live KDE ISO includes the Tanux Aperture Plymouth splash, CX Flow colors and icons, green Flow wallpaper, global menu and compact floating dock.
- `livemedia-creator --no-virt` requires loop-device access (privileged Docker runner). If GitLab shared runners block loop mounts, attach a privileged self-hosted runner (e.g., on `ubulabs`) in [CI/CD Runner settings](https://gitlab.com/kanthi/tanux/-/settings/ci_cd#js-runners-settings).
- Trigger builds at [GitLab Pipelines](https://gitlab.com/kanthi/tanux/-/pipelines/new).
