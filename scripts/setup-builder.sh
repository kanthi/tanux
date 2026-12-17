#!/usr/bin/env bash
set -euo pipefail

VM_NAME="${TANUX_BUILDER:-tanux-builder}"

if ! command -v orb >/dev/null 2>&1; then
  echo "Error: OrbStack CLI ('orb') is required on macOS." >&2
  exit 1
fi

if ! orb list -q | grep -qx "${VM_NAME}"; then
  echo "Creating Fedora OrbStack builder '${VM_NAME}'..."
  orb create fedora:43 "${VM_NAME}"
fi

echo "Installing build dependencies inside '${VM_NAME}'..."
orb -m "${VM_NAME}" sudo dnf5 install -y \
  rpm-build \
  createrepo_c \
  lorax \
  lorax-lmc-novirt \
  pykickstart \
  isomd5sum \
  xorriso \
  librsvg2-tools \
  python3 \
  curl

echo "Builder '${VM_NAME}' is ready."
