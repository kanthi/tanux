#!/usr/bin/env bash
# Create or update a VMware Fusion VM for Tanux with a clean, readable fixed
# display resolution (auto-resolution / Retina raw-pixel passthrough disabled).
#
# Usage:
#   ./scripts/fusion-vm.sh [--start]
#
# Environment overrides:
#   TANUX_ISO            Path to Tanux ISO (default: newest live/other ISO in build/)
#   TANUX_VM_DIR         Path to .vmwarevm bundle (default: build/Tanux-Live-45.vmwarevm)
#   TANUX_VM_NAME        Display name in Fusion (default: "Tanux Live 45 KDE")
#   TANUX_VM_MEM         RAM in MiB (default: 6144)
#   TANUX_VM_CPUS        vCPUs (default: 4)
#   TANUX_VM_3D          Enable Metal 3D acceleration TRUE|FALSE (default: TRUE)
#   TANUX_VM_VRAM_KB     3D graphics memory in KiB (default: 1048576 = 1 GiB)
#   TANUX_VM_MAX_WIDTH   Fixed max guest width in pixels (default: 1920)
#   TANUX_VM_MAX_HEIGHT  Fixed max guest height in pixels (default: 1080)
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
START_VM=0
for arg in "$@"; do
  case "${arg}" in
    --start) START_VM=1 ;;
    -h|--help)
      sed -n '2,17p' "$0"
      exit 0
      ;;
    *)
      echo "Unknown argument: ${arg}" >&2
      exit 1
      ;;
  esac
done

ISO_PATH="${TANUX_ISO:-$(ls -t "${ROOT_DIR}"/build/tanux-live-kde-*.iso "${ROOT_DIR}"/build/tanux-*.iso 2>/dev/null | head -n 1 || true)}"

if [[ -z "${ISO_PATH}" || ! -f "${ISO_PATH}" ]]; then
  echo "No built Tanux ISO found in ${ROOT_DIR}/build/. Run ./scripts/build-iso.sh live first." >&2
  exit 1
fi
ISO_PATH="$(cd "$(dirname "${ISO_PATH}")" && pwd)/$(basename "${ISO_PATH}")"

VM_DIR="${TANUX_VM_DIR:-${ROOT_DIR}/build/Tanux-Live-45.vmwarevm}"
VM_BASE="$(basename "${VM_DIR}" .vmwarevm)"
VMX_PATH="${VM_DIR}/${VM_BASE}.vmx"
VMXF_PATH="${VM_DIR}/${VM_BASE}.vmxf"
VM_NAME="${TANUX_VM_NAME:-Tanux Live 45 KDE}"
VM_MEM="${TANUX_VM_MEM:-6144}"
VM_CPUS="${TANUX_VM_CPUS:-4}"
VM_3D="${TANUX_VM_3D:-TRUE}"
VM_VRAM_KB="${TANUX_VM_VRAM_KB:-1048576}"
VM_MAX_WIDTH="${TANUX_VM_MAX_WIDTH:-1920}"
VM_MAX_HEIGHT="${TANUX_VM_MAX_HEIGHT:-1080}"

case "$(uname -m)" in
  arm64|aarch64) GUEST_OS="arm-other6xlinux-64" ;;
  x86_64|amd64)  GUEST_OS="other6xlinux-64" ;;
  *)             GUEST_OS="other6xlinux-64" ;;
esac

VMRUN="/Applications/VMware Fusion.app/Contents/Public/vmrun"
if [[ -x "${VMRUN}" ]] && "${VMRUN}" list 2>/dev/null | grep -Fqx "${VMX_PATH}"; then
  echo "Error: VM is currently running (${VMX_PATH}). Power it off before updating VMX." >&2
  exit 1
fi

mkdir -p "${VM_DIR}"

# Preserve existing VM UUIDs if present so Fusion never prompts "Moved or Copied?".
UUID_BIOS=""
UUID_LOC=""
if [[ -f "${VMX_PATH}" ]]; then
  UUID_BIOS="$(sed -n 's/^uuid\.bios = "\(.*\)"$/\1/p' "${VMX_PATH}" | head -n 1 || true)"
  UUID_LOC="$(sed -n 's/^uuid\.location = "\(.*\)"$/\1/p' "${VMX_PATH}" | head -n 1 || true)"
fi

cat > "${VMX_PATH}" <<EOF
.encoding = "UTF-8"
config.version = "8"
virtualHW.version = "21"
virtualHW.productCompatibility = "hosted"
displayName = "${VM_NAME}"
guestOS = "${GUEST_OS}"
firmware = "efi"
memsize = "${VM_MEM}"
numvcpus = "${VM_CPUS}"
extendedConfigFile = "${VM_BASE}.vmxf"

# PCIe & storage (Live ISO CD-ROM)
pciBridge0.present = "TRUE"
pciBridge4.present = "TRUE"
pciBridge4.virtualDev = "pcieRootPort"
pciBridge4.functions = "8"
sata0.present = "TRUE"
sata0:0.present = "TRUE"
sata0:0.deviceType = "cdrom-image"
sata0:0.fileName = "${ISO_PATH}"
sata0:0.startConnected = "TRUE"

# Fixed, readable display resolution (auto-resolution / Retina passthrough disabled)
# Caps guest SVGA at ${VM_MAX_WIDTH}x${VM_MAX_HEIGHT} so Fusion never pushes raw
# 5K/Retina backing pixels (e.g. 5120x2622) at 100% Linux scale. Fusion stretches
# the guest image cleanly in windowed/fullscreen mode on both a 2K external
# monitor and the Mac's internal display.
svga.present = "TRUE"
svga.autodetect = "FALSE"
svga.numDisplays = "1"
svga.maxWidth = "${VM_MAX_WIDTH}"
svga.maxHeight = "${VM_MAX_HEIGHT}"
svga.guestBackedPrimaryAware = "TRUE"
svga.vramSize = "268435456"
svga.graphicsMemoryKB = "${VM_VRAM_KB}"
mks.enable3d = "${VM_3D}"
gui.fitGuestUsingNativeDisplayResolution = "FALSE"
gui.applyHostDisplayScalingToGuest = "FALSE"
gui.enableStretchGuest = "TRUE"
pref.autoFit = "FALSE"
pref.autoFitGuestToWindow = "FALSE"

# Input (USB xHCI + seamless HID pointer)
usb_xhci.present = "TRUE"
usb_xhci:4.present = "TRUE"
usb_xhci:4.deviceType = "hid"
usb_xhci:4.port = "4"
usb_xhci:4.parent = "-1"
usb_xhci:6.speed = "2"
usb_xhci:6.present = "TRUE"
usb_xhci:6.deviceType = "hub"
usb_xhci:6.port = "6"
usb_xhci:6.parent = "-1"
usb_xhci:7.speed = "4"
usb_xhci:7.present = "TRUE"
usb_xhci:7.deviceType = "hub"
usb_xhci:7.port = "7"
usb_xhci:7.parent = "-1"

# Networking, audio, and VMCI (for open-vm-tools RPC)
ethernet0.present = "TRUE"
ethernet0.virtualDev = "vmxnet3"
ethernet0.connectionType = "nat"
ethernet0.addressType = "generated"
sound.present = "TRUE"
sound.virtualDev = "hdaudio"
sound.autoDetect = "TRUE"
vmci0.present = "TRUE"
tools.syncTime = "TRUE"
softPowerOff = "TRUE"
EOF

if [[ -n "${UUID_BIOS}" ]]; then
  echo "uuid.bios = \"${UUID_BIOS}\"" >> "${VMX_PATH}"
fi
if [[ -n "${UUID_LOC}" ]]; then
  echo "uuid.location = \"${UUID_LOC}\"" >> "${VMX_PATH}"
fi

if [[ ! -f "${VMXF_PATH}" ]]; then
  cat > "${VMXF_PATH}" <<EOF
<?xml version="1.0"?>
<Foundry>
<VM>
<VMId type="string">52 4d f9 0b e2 20 65 a3-f9 f8 8c 1c 73 c7 48 45</VMId>
<ClientMetaData>
<clientMetaDataAttributes/>
<HistoryEventList/>
</ClientMetaData>
<vmxPathName type="string">${VM_BASE}.vmx</vmxPathName></VM></Foundry>
EOF
fi

echo "VMware Fusion VM configured: ${VMX_PATH}"
echo "  ISO:     ${ISO_PATH}"
echo "  GuestOS: ${GUEST_OS} | RAM: ${VM_MEM} MiB | vCPUs: ${VM_CPUS}"
echo "  Display: fixed max ${VM_MAX_WIDTH}x${VM_MAX_HEIGHT} (svga.autodetect=FALSE, auto-fit OFF, stretch enabled, mks.enable3d=${VM_3D}, VRAM=${VM_VRAM_KB} KiB)"

if [[ "${START_VM}" == "1" ]]; then
  if [[ -x "${VMRUN}" ]]; then
    "${VMRUN}" -T fusion start "${VMX_PATH}" gui
  else
    open -a "VMware Fusion" "${VMX_PATH}"
  fi
fi
