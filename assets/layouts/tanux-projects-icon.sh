#!/bin/sh
# KDE recognizes the classic XDG locations. Fedora also defines PROJECTS.
set -eu
projects=$(xdg-user-dir PROJECTS) || exit 0
case "$projects" in
    "$HOME"/*) ;;
    *) exit 0 ;;
esac
[ -d "$projects" ] && [ ! -L "$projects" ] || exit 0
cd -P "$projects" || exit 0
case "$PWD" in
    "$HOME"/*) ;;
    *) exit 0 ;;
esac
# Preserve existing Dolphin metadata, including custom icon choices.
[ ! -e .directory ] && [ ! -L .directory ] || exit 0
set -C
printf '%s\n' '[Desktop Entry]' 'Type=Directory' 'Icon=folder-projects' > .directory
