#!/usr/bin/env bash
# Run in a Fedora build environment with librsvg2-tools, xorriso and isomd5sum.
set -euo pipefail
cd "$(dirname "$0")/.."
src=${1:?Fedora 45 x86_64 netinstall ISO}
out=${2:?new ISO path}
if [[ -e "$out" || -L "$out" ]]; then
  echo "Choose a new ISO path. $out already exists." >&2
  exit 1
fi
menu=build/generated/grub/grub-everything.cfg
test -s "$menu"
test -s build/tanux-repo/repodata/repomd.xml
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
mkdir -p "$dir/cx/icons"
cp assets/grub/theme.txt "$dir/cx/"
rsvg-convert -w 64 assets/tanux-logo.svg -o "$dir/cx/aperture.png"
while read -r id icon; do
  rsvg-convert -w 48 -h 48 "assets/icons/cx-dimensional/scalable/$icon.svg" -o "$dir/cx/icons/$id.png"
done <<'ICONS'
kde apps/system-file-manager
kdekute apps/systemsettings
hyprland apps/utilities-terminal
security apps/keepassxc
server-minimal devices/server
server-web apps/internet-web-browser
server-containers apps/ark
server-db devices/drive-harddisk
ICONS
# A missing edition icon otherwise produces an empty slot in GRUB.
while read -r id; do
  test -s "$dir/cx/icons/$id.png" || { echo "Missing boot icon for $id" >&2; exit 1; }
  test -s "build/generated/ks/everything/$id.ks"
done < <(sed -n 's/^menuentry .* --class \([^ ]*\) .*/\1/p' "$menu")
cat >"$dir/menu.cfg" <<'GRUB'
search --no-floppy --set=root -l TANUX-45
set gfxmode=1024x768,auto
set gfxpayload=keep
if loadfont /EFI/BOOT/fonts/unicode.pf2; then
  insmod all_video
  insmod gfxterm
  insmod png
  insmod gfxmenu
  terminal_output gfxterm
  set theme=/cx/theme.txt
  export theme
fi
GRUB
sed -E 's/^set timeout=.*/set timeout=-1/' "$menu" >>"$dir/menu.cfg"
xorriso -indev "$src" -outdev "$out" -volid TANUX-45 \
  -map "$dir/menu.cfg" /EFI/BOOT/grub.cfg -map "$dir/menu.cfg" /boot/grub2/grub.cfg \
  -map "$dir/cx" /cx -map build/generated/ks/everything /ks/everything \
  -map build/tanux-repo /tanux-repo -boot_image any replay -commit -end
implantisomd5 --force "$out"
checkisomd5 "$out"
