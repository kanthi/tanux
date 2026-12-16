#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_NAME="${TANUX_BUILDER:-tanux-builder}"
GEN_DIR="${ROOT_DIR}/build/generated"

python3 "${ROOT_DIR}/installer/build_configs.py" --out "${GEN_DIR}"

echo "Validating Kickstarts with ksvalidator inside '${VM_NAME}'..."
orb -m "${VM_NAME}" bash -lc "
  set -euo pipefail
  for ks in '${GEN_DIR}'/ks/*/*.ks; do
    echo '--> Validating' \"\${ks#${GEN_DIR}/}\"
    ksvalidator -v F43 \"\$ks\" || ksvalidator \"\$ks\"
  done
"

echo "All Kickstarts validated."
