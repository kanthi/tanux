#!/usr/bin/env bash
# Boot and test a Tanux x86_64 ISO or installed disk in QEMU/KVM (UEFI).
#
#   ./scripts/x86/kvm-vm.sh          # new 30G disk, boot newest x86_64 ISO
#                                    # (or TANUX_ISO=/path/to.iso)
#   ./scripts/x86/kvm-vm.sh disk     # keep disk, boot installed system
#   ./scripts/x86/kvm-vm.sh stop     # power off the running VM
#
# Optional VNC (e.g. for macOS Screen Sharing over SSH tunnel):
#   TANUX_VM_VNC_PORT=5901 TANUX_VM_VNC_PASSWORD=tanux ./scripts/x86/kvm-vm.sh
set -euo pipefail

OUT="${TANUX_OUT:-$HOME/Workspace/KVM/tanux}"
VM_DIR="$OUT/vm${TANUX_VM_SUFFIX:+-$TANUX_VM_SUFFIX}"
DISK="$VM_DIR/tanux-test.qcow2"
VARS="$VM_DIR/OVMF_VARS.fd"
PIDFILE="$VM_DIR/qemu.pid"
MON="$VM_DIR/qemu.mon"
MODE="${1:-iso}"

CPUS="${TANUX_VM_CPUS:-4}"
RAM="${TANUX_VM_RAM:-4096}"
DISK_SIZE="${TANUX_VM_DISK_SIZE:-30G}"
VNC_PORT="${TANUX_VM_VNC_PORT:-}"
VNC_PASSWORD="${TANUX_VM_VNC_PASSWORD:-}"

OVMF_CODE=""
for p in /usr/share/edk2/x64/OVMF_CODE.4m.fd /usr/share/OVMF/OVMF_CODE_4M.fd /usr/share/OVMF/OVMF_CODE.fd; do
  [ -f "$p" ] && OVMF_CODE="$p" && break
done
OVMF_VARS_SRC=""
for p in /usr/share/edk2/x64/OVMF_VARS.4m.fd /usr/share/OVMF/OVMF_VARS_4M.fd /usr/share/OVMF/OVMF_VARS.fd; do
  [ -f "$p" ] && OVMF_VARS_SRC="$p" && break
done

if [ -z "$OVMF_CODE" ] || [ -z "$OVMF_VARS_SRC" ]; then
  echo "Error: OVMF UEFI firmware not found (install edk2-ovmf)." >&2
  exit 1
fi

stop_vm() {
  if [ -f "$PIDFILE" ]; then
    local pid
    pid=$(cat "$PIDFILE")
    if kill -0 "$pid" 2>/dev/null; then
      kill "$pid" 2>/dev/null || true
      sleep 1
      kill -9 "$pid" 2>/dev/null || true
    fi
    rm -f "$PIDFILE" "$MON"
  fi
}

if [ "$MODE" = stop ]; then
  stop_vm
  echo "Stopped."
  exit 0
fi

stop_vm

EXTRA_ARGS=()
if [ "$MODE" = iso ]; then
  ISO="${TANUX_ISO:-$(ls -t "$OUT"/tanux-*x86_64*.iso "$OUT"/tanux-*.iso 2>/dev/null | head -1 || true)}"
  if [ -z "$ISO" ] || [ ! -f "$ISO" ]; then
    echo "Error: No Tanux ISO found in $OUT. Run ./scripts/x86/build-iso.sh first or set TANUX_ISO." >&2
    exit 1
  fi
  rm -rf "$VM_DIR"
  mkdir -p "$VM_DIR"
  qemu-img create -f qcow2 "$DISK" "$DISK_SIZE" >/dev/null
  cp "$OVMF_VARS_SRC" "$VARS"
  EXTRA_ARGS+=(-drive "file=$ISO,media=cdrom,readonly=on")
  echo "Booting ISO: $ISO"
elif [ "$MODE" = disk ]; then
  if [ ! -f "$DISK" ]; then
    echo "Error: No existing disk at $DISK. Run '$0 iso' first." >&2
    exit 1
  fi
  echo "Booting installed disk: $DISK"
else
  echo "usage: $0 [iso|disk|stop]" >&2
  exit 1
fi

DISPLAY_ARGS=(-display gtk,gl=on -device virtio-vga-gl)
VNC_BIND="${TANUX_VM_VNC_BIND:-127.0.0.1}"
if [ -n "$VNC_PORT" ]; then
  VNC_NUM=$((VNC_PORT - 5900))
  if [ -n "$VNC_PASSWORD" ]; then
    rm -f "$MON"
    DISPLAY_ARGS=(-display none -vnc "${VNC_BIND}:${VNC_NUM},password=on" -device VGA -monitor "unix:${MON},server,nowait")
  else
    DISPLAY_ARGS=(-display none -vnc "${VNC_BIND}:${VNC_NUM}" -device VGA)
  fi
fi

qemu-system-x86_64 \
  -enable-kvm \
  -machine q35,accel=kvm \
  -cpu host \
  -smp "$CPUS" \
  -m "$RAM" \
  -drive "if=pflash,format=raw,readonly=on,file=$OVMF_CODE" \
  -drive "if=pflash,format=raw,file=$VARS" \
  -drive "file=$DISK,if=virtio,format=qcow2" \
  -netdev user,id=net0 \
  -device virtio-net-pci,netdev=net0 \
  -device qemu-xhci \
  -device usb-tablet \
  "${DISPLAY_ARGS[@]}" \
  "${EXTRA_ARGS[@]}" \
  -pidfile "$PIDFILE" \
  -daemonize

if [ -n "$VNC_PORT" ] && [ -n "$VNC_PASSWORD" ]; then
  for _ in $(seq 1 20); do
    [ -S "$MON" ] && break
    sleep 0.1
  done
  if [ ! -S "$MON" ]; then
    echo "Error: QEMU monitor socket $MON did not appear." >&2
    exit 1
  fi
  VNC_PASSWORD="$VNC_PASSWORD" python3 - "$MON" <<'PY'
import os, socket, sys, time
pw = os.environ["VNC_PASSWORD"]
with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
    s.connect(sys.argv[1])
    s.recv(4096)
    s.sendall(f"set_password vnc {pw}\r\n".encode())
    time.sleep(0.15)
    s.recv(4096)
PY
  echo "VNC listening on ${VNC_BIND}:${VNC_PORT} (password auth enabled)"
elif [ -n "$VNC_PORT" ]; then
  echo "VNC listening on ${VNC_BIND}:${VNC_PORT} (no password)"
fi

echo "Started Tanux KVM VM (PID $(cat "$PIDFILE")). Stop with: $0 stop"
