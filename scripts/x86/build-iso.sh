#!/usr/bin/env bash
# Build Tanux x86_64 ISOs on Linux using a privileged Fedora container (podman/docker) + KVM.
#
#   ./scripts/x86/build-iso.sh [everything|live|server|all]
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
TARGET="${1:-everything}"
FEDORA_VER="45"
ARCH="x86_64"
FEDORA_IMAGE="${TANUX_FEDORA_IMAGE:-registry.fedoraproject.org/fedora:45}"
ENGINE="${TANUX_CONTAINER_ENGINE:-$(command -v podman || command -v docker || true)}"

if [[ -z "${ENGINE}" ]]; then
  echo "Error: podman or docker is required." >&2
  exit 1
fi

GEN_DIR="${ROOT_DIR}/build/generated"
REPO_DIR="${ROOT_DIR}/build/tanux-repo"
ISO_CACHE="${ROOT_DIR}/build/upstream"
OUT_DIR="${TANUX_OUT:-$HOME/Workspace/KVM/tanux}"

mkdir -p "${GEN_DIR}" "${ISO_CACHE}" "${OUT_DIR}"

# Ensure RPMs and Kickstarts are fresh
if [[ "${TANUX_SKIP_RPMS:-0}" != "1" ]]; then
  "${ROOT_DIR}/scripts/x86/build-rpms.sh"
fi
python3 "${ROOT_DIR}/installer/build_configs.py" \
  --out "${GEN_DIR}" \
  --tanux-repo "file:///work/build/tanux-repo"

fetch_netinst() {
  local iso_path="${ISO_CACHE}/Fedora-Everything-netinst-${ARCH}-${FEDORA_VER}.iso"
  if [[ ! -f "${iso_path}" ]]; then
    echo "Error: Place upstream Fedora ${FEDORA_VER} Everything netinst ISO at:" >&2
    echo "  ${iso_path}" >&2
    echo "Or set TANUX_UPSTREAM_ISO=/path/to/Fedora-Everything-netinst.iso" >&2
    exit 1
  fi
  echo "${iso_path}"
}

build_netinst_variant() {
  local variant="$1"   # everything | server
  local upstream="${TANUX_UPSTREAM_ISO:-$(fetch_netinst)}"
  local out_iso="${OUT_DIR}/tanux-${variant}-${FEDORA_VER}-${ARCH}.iso"
  local stage_dir="${ROOT_DIR}/build/stage-${variant}-${ARCH}"

  if [[ "${variant}" == "everything" ]]; then
    rm -f "${out_iso}"
    echo "Building Tanux ${variant} (${ARCH}) ISO with CX Dimensional boot menu -> ${out_iso}"
    "${ENGINE}" run --rm \
      -v "${ROOT_DIR}:/work" \
      -v "${OUT_DIR}:/out" \
      -v "$(dirname "${upstream}"):/upstream:ro" \
      -w /work \
      "${FEDORA_IMAGE}" \
      bash -lc "
        set -euo pipefail
        dnf -y install librsvg2-tools xorriso isomd5sum >/dev/null
        ./scripts/cx-boot.sh '/upstream/$(basename "${upstream}")' '/out/$(basename "${out_iso}")'
      "
    return
  fi

  rm -rf "${stage_dir}"
  mkdir -p "${stage_dir}/ks/${variant}" "${stage_dir}/tanux-repo"
  cp -a "${GEN_DIR}/ks/${variant}/"*.ks "${stage_dir}/ks/${variant}/"
  cp -a "${REPO_DIR}/"* "${stage_dir}/tanux-repo/"

  echo "Building Tanux ${variant} (${ARCH}) ISO -> ${out_iso}"
  sudo "${ENGINE}" run --rm --privileged \
    --network=host \
    -v "${ROOT_DIR}:/work" \
    -v "${OUT_DIR}:/out" \
    -v "$(dirname "${upstream}"):/upstream:ro" \
    "${FEDORA_IMAGE}" \
    bash -lc "
      set -euo pipefail
      dnf -y install lorax >/dev/null
      mkksiso \
        --volid 'TANUX-${FEDORA_VER}' \
        --add '/work/build/stage-${variant}-${ARCH}/ks' \
        --add '/work/build/stage-${variant}-${ARCH}/tanux-repo' \
        '/upstream/$(basename "${upstream}")' \
        '/out/$(basename "${out_iso}")'
    "
}

build_live_iso() {
  local out_iso="${OUT_DIR}/tanux-live-kde-${FEDORA_VER}-${ARCH}.iso"
  local dnf_cache="${ROOT_DIR}/build/dnf-cache"
  local comp="${TANUX_LIVE_COMPRESSION:-zstd}"
  mkdir -p "${dnf_cache}"

  echo "Building Tanux Live Desktop (${ARCH}, ${comp}) ISO -> ${out_iso}"
  sudo "${ENGINE}" run --rm -i --privileged \
    --network=host \
    -v /dev:/dev \
    -v "${ROOT_DIR}:/work" \
    -v "${OUT_DIR}:/out" \
    -v "${dnf_cache}:/var/cache/libdnf5" \
    -e "ARCH=${ARCH}" \
    -e "FEDORA_VER=${FEDORA_VER}" \
    -e "OUT_ISO_NAME=$(basename "${out_iso}")" \
    -e "LIVE_COMP=${comp}" \
    -e "REUSE_FS_IMAGE=${TANUX_LIVE_FS_IMAGE:-}" \
    "${FEDORA_IMAGE}" \
    bash -s <<'INNER'
set -euo pipefail
dnf -y --setopt=keepcache=True install lorax-lmc-novirt pykickstart policycoreutils isomd5sum >/dev/null

LMC_EXTRA=()
rm -rf "/work/build/lmc-tmp"
mkdir -p "/work/build/lmc-tmp"
if [[ -n "${REUSE_FS_IMAGE}" ]]; then
  echo "Reusing existing rootfs image: ${REUSE_FS_IMAGE}"
  mv "${REUSE_FS_IMAGE}" /work/build/reuse-rootfs.img
  rm -rf "/work/build/lmc-live-${ARCH}" "/work/build/lmc-live-${ARCH}.log"
  mkdir -p /mnt/patchroot
  mount -o loop /work/build/reuse-rootfs.img /mnt/patchroot
  dnf -y --installroot=/mnt/patchroot --releasever="${FEDORA_VER}" --setopt=install_weak_deps=False \
    install grub2-pc-modules grub2-efi-x64-cdboot
  umount /mnt/patchroot
  LMC_EXTRA=(--fs-image /work/build/reuse-rootfs.img)
else
  rm -rf "/work/build/lmc-live-${ARCH}" "/work/build/lmc-live-${ARCH}.log" "/work/build/reuse-rootfs.img"
fi

tmpl_dir="$(mktemp -d)"
trap 'rm -rf "${tmpl_dir}"' EXIT
cp -a /usr/share/lorax/templates.d/99-generic/. "${tmpl_dir}/"
sed -i -e 's/^set default="1"$/set default="0"/' \
  -e 's/^set timeout=60$/set timeout=5\nset color_normal=light-gray\/black\nset color_highlight=black\/light-cyan/' \
  -e 's/--class red/--class tanux/g' \
  -e 's/--class fedora/--class tanux/g' \
  -e 's/Install @PRODUCT@ @VERSION@ in basic graphics mode/Start @PRODUCT@ @VERSION@ in basic graphics mode/g' \
  "${tmpl_dir}"/live/config_files/*/grub2-*.cfg

if ! livemedia-creator \
  --lorax-templates "${tmpl_dir}" \
  --make-iso \
  --no-virt \
  --iso-only \
  --compression "${LIVE_COMP}" \
  --tmp "/work/build/lmc-tmp" \
  --iso-name "${OUT_ISO_NAME}" \
  --project 'Tanux' \
  --releasever "${FEDORA_VER}" \
  --volid "TANUX-LIVE-${FEDORA_VER}" \
  --ks '/work/build/generated/ks/live/tanux-live-kde.ks' \
  --logfile "/work/build/lmc-live-${ARCH}.log" \
  --resultdir "/work/build/lmc-live-${ARCH}" \
  "${LMC_EXTRA[@]}"; then
  chmod -R a+r /work/build/anaconda 2>/dev/null || true
  echo '--- anaconda/packaging errors ---' >&2
  grep -iE 'error|fail|conflict|cannot|traceback|exception|transaction|denied|no space|gpg' /work/build/anaconda/packaging.log /work/build/anaconda/anaconda.log 2>/dev/null | tail -n 40 >&2 || true
  exit 1
fi
implantisomd5 --force "/work/build/lmc-live-${ARCH}/${OUT_ISO_NAME}"
mv "/work/build/lmc-live-${ARCH}/${OUT_ISO_NAME}" "/out/${OUT_ISO_NAME}"
INNER
}

case "${TARGET}" in
  everything)
    build_netinst_variant everything
    ;;
  server)
    build_netinst_variant server
    ;;
  live)
    build_live_iso
    ;;
  all)
    build_netinst_variant everything
    build_live_iso
    build_netinst_variant server
    ;;
  *)
    echo "Usage: $0 [everything|live|server|all]" >&2
    exit 1
    ;;
esac

ls -lht "${OUT_DIR}"/tanux-*${ARCH}*.iso 2>/dev/null || true
