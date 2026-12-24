#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_NAME="${TANUX_BUILDER:-tanux-builder}"
TARGET="${1:-everything}"
FEDORA_VER="45"

detect_arch() {
  case "$(uname -m)" in
    arm64|aarch64) echo "aarch64" ;;
    x86_64|amd64)  echo "x86_64" ;;
    *)             uname -m ;;
  esac
}
ARCH="${TANUX_ARCH:-$(detect_arch)}"

GEN_DIR="${ROOT_DIR}/build/generated"
REPO_DIR="${ROOT_DIR}/build/tanux-repo"
ISO_CACHE="${ROOT_DIR}/build/upstream"
OUT_DIR="${ROOT_DIR}/build"

mkdir -p "${GEN_DIR}" "${ISO_CACHE}" "${OUT_DIR}"

# Always stop the OrbStack builder VM after building to free resources for test VMs.
trap 'orb stop "${VM_NAME}" >/dev/null 2>&1 || true' EXIT

# Ensure RPMs and Kickstarts are fresh
if [[ "${TANUX_SKIP_RPMS:-0}" != "1" ]]; then
  "${ROOT_DIR}/scripts/build-rpms.sh"
fi
rm -rf "${GEN_DIR}/ks"
python3 "${ROOT_DIR}/installer/build_configs.py" \
  --out "${GEN_DIR}" \
  --tanux-repo "file://${REPO_DIR}"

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
  local stage_dir="${ROOT_DIR}/build/stage-${variant}"

  if [[ "$variant" == everything && "$ARCH" == x86_64 ]]; then
    orb -m "$VM_NAME" "$ROOT_DIR/scripts/cx-boot.sh" "$upstream" "$out_iso"
    return
  fi

  rm -rf "${stage_dir}"
  mkdir -p "${stage_dir}/ks/${variant}" "${stage_dir}/tanux-repo"
  cp -a "${GEN_DIR}/ks/${variant}/"*.ks "${stage_dir}/ks/${variant}/"
  cp -a "${REPO_DIR}/"* "${stage_dir}/tanux-repo/"

  echo "Building Tanux ${variant} ISO -> ${out_iso}"
  orb -m "${VM_NAME}" sudo mkksiso \
    --volid "TANUX-${FEDORA_VER}" \
    --add "${stage_dir}/ks" \
    --add "${stage_dir}/tanux-repo" \
    "${upstream}" "${out_iso}"
}

build_live_iso() {
  local out_iso="${OUT_DIR}/tanux-live-kde-${FEDORA_VER}-${ARCH}.iso"
  local lmc_out="${ROOT_DIR}/build/lmc-live"
  rm -rf "${lmc_out}"

  echo "Building Tanux Live Desktop ISO (KDE Plasma) -> ${out_iso}"
  # OrbStack boots ARM without EFI. Expose the target firmware marker only
  # inside this build so Anaconda selects its Aarch64EFI platform.
  orb -m "${VM_NAME}" sudo unshare --mount --propagation private bash -ec '
    cd "$1"
    shift
    if [[ $(uname -m) == aarch64 && ! -d /sys/firmware/efi ]]; then
      mount -t tmpfs tmpfs /sys/firmware
      mkdir /sys/firmware/efi
    fi
    tmpl_dir="$(mktemp -d)"
    trap "rm -rf \"${tmpl_dir}\"" EXIT
    cp -a /usr/share/lorax/templates.d/99-generic/. "${tmpl_dir}/"
    sed -i -e "s/^set default=\"1\"\$/set default=\"0\"/" \
      -e "s/^set timeout=60\$/set timeout=5\nset color_normal=light-gray\/black\nset color_highlight=black\/light-cyan/" \
      -e "s/--class red/--class tanux/g" \
      -e "s/--class fedora/--class tanux/g" \
      -e "s/Install @PRODUCT@ @VERSION@ in basic graphics mode/Start @PRODUCT@ @VERSION@ in basic graphics mode/g" \
      "${tmpl_dir}"/live/config_files/*/grub2-*.cfg
    livemedia-creator --lorax-templates "${tmpl_dir}" "$@" < /dev/null
  ' tanux-live "${OUT_DIR}" \
    --nomacboot \
    --make-iso \
    --no-virt \
    --iso-only \
    --compression xz \
    --iso-name "$(basename "${out_iso}")" \
    --project "Tanux" \
    --releasever "${FEDORA_VER}" \
    --volid "TANUX-LIVE-${FEDORA_VER}" \
    --ks "${GEN_DIR}/ks/live/tanux-live-kde.ks" \
    --resultdir "${lmc_out}"

  mv "${lmc_out}/$(basename "${out_iso}")" "${out_iso}"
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
