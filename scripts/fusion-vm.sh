#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ISO_PATH="${TANUX_ISO:-$(ls -t "${ROOT_DIR}"/build/tanux-*.iso 2>/dev/null | head -n 1 || true)}"

if [[ -z "${ISO_PATH}" || ! -f "${ISO_PATH}" ]]; then
  echo "No built Tanux ISO found in ${ROOT_DIR}/build/. Run ./scripts/build-iso.sh first." >&2
  exit 1
fi

echo "Ready to boot in VMware Fusion: ${ISO_PATH}"
echo "Set TANUX_ISO=/path/to/iso to choose a specific image."
