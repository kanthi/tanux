#!/usr/bin/env bash
# Build Tanux noarch RPMs on Linux (x86_64) using a Fedora container (podman/docker).
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT_REPO="${ROOT_DIR}/build/tanux-repo"
FEDORA_IMAGE="${TANUX_FEDORA_IMAGE:-registry.fedoraproject.org/fedora:45}"
ENGINE="${TANUX_CONTAINER_ENGINE:-$(command -v podman || command -v docker || true)}"

if [[ -z "${ENGINE}" ]]; then
  echo "Error: podman or docker is required." >&2
  exit 1
fi

mkdir -p "${OUT_REPO}" "${ROOT_DIR}/build/sources"

echo "Packaging asset tarballs..."
tar -czf "${ROOT_DIR}/build/sources/tanux-assets.tar.gz" -C "${ROOT_DIR}" \
  assets/tanux-logo.svg assets/tanux-mark.svg assets/plymouth assets/wallpapers assets/icons assets/plasma assets/aurorae
tar -czf "${ROOT_DIR}/build/sources/tanux-layouts.tar.gz" -C "${ROOT_DIR}" assets/layouts
tar -czf "${ROOT_DIR}/build/sources/tanux-hyprland.tar.gz" -C "${ROOT_DIR}" assets/hyprland

echo "Building Tanux noarch RPMs inside ${FEDORA_IMAGE} (${ENGINE})..."
"${ENGINE}" run --rm \
  -v "${ROOT_DIR}:/work" \
  -w /work \
  "${FEDORA_IMAGE}" \
  bash -lc '
    set -euo pipefail
    dnf -y install rpm-build createrepo_c librsvg2-tools >/dev/null
    mkdir -p /root/rpmbuild/{BUILD,RPMS,SOURCES,SPECS,SRPMS}
    cp /work/build/sources/*.tar.gz /root/rpmbuild/SOURCES/
    for spec in /work/rpm/*.spec; do
      echo "--> Building $(basename "$spec")"
      rpmbuild -bb "$spec"
    done
    rm -rf /work/build/tanux-repo/*
    cp /root/rpmbuild/RPMS/noarch/*.rpm /work/build/tanux-repo/
    createrepo_c /work/build/tanux-repo
  '

echo "Local Tanux RPM repository ready at ${OUT_REPO}"
