#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_NAME="${TANUX_BUILDER:-tanux-builder}"
OUT_REPO="${ROOT_DIR}/build/tanux-repo"

mkdir -p "${OUT_REPO}" "${ROOT_DIR}/build/sources"

# Keep macOS AppleDouble resource forks out of Linux RPMs.
export COPYFILE_DISABLE=1
echo "Packaging asset tarballs..."
tar -czf "${ROOT_DIR}/build/sources/tanux-assets.tar.gz" -C "${ROOT_DIR}" \
  assets/tanux-logo.svg assets/tanux-mark.svg assets/plymouth assets/wallpapers assets/icons assets/plasma assets/aurorae
tar -czf "${ROOT_DIR}/build/sources/tanux-layouts.tar.gz" -C "${ROOT_DIR}" assets/layouts
tar -czf "${ROOT_DIR}/build/sources/tanux-hyprland.tar.gz" -C "${ROOT_DIR}" assets/hyprland

echo "Building Tanux noarch RPMs inside '${VM_NAME}'..."
orb -m "${VM_NAME}" bash -lc "
  set -euo pipefail
  mkdir -p ~/rpmbuild/{BUILD,RPMS,SOURCES,SPECS,SRPMS}
  output=\$(mktemp -d)
  cp '${ROOT_DIR}/build/sources/'*.tar.gz ~/rpmbuild/SOURCES/
  for spec in '${ROOT_DIR}/rpm/'*.spec; do
    echo '--> Building' \$(basename \"\$spec\")
    rpmbuild --define \"_rpmdir \$output\" -bb \"\$spec\"
  done
  rm -rf '${OUT_REPO}'/*
  cp \"\$output\"/noarch/*.rpm '${OUT_REPO}/'
  createrepo_c '${OUT_REPO}'
"

echo "Local Tanux RPM repository ready at ${OUT_REPO}"
