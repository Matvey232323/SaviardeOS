#!/bin/bash
# Шаг 1: базовая система Ubuntu 24.04 (noble) в /srv/saviarde/chroot
set -euo pipefail
R=/srv/saviarde/chroot
MIRROR=http://archive.ubuntu.com/ubuntu
if [ ! -x "$R/usr/bin/apt-get" ]; then
  debootstrap --arch=amd64 --variant=minbase --components=main,restricted,universe,multiverse noble "$R" "$MIRROR"
fi
cat > "$R/etc/apt/sources.list.d/ubuntu.sources" <<SRC
Types: deb
URIs: $MIRROR
Suites: noble noble-updates noble-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: http://security.ubuntu.com/ubuntu
Suites: noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
SRC
: > "$R/etc/apt/sources.list"
# без snap
cat > "$R/etc/apt/preferences.d/no-snap.pref" <<PIN
Package: snapd
Pin: release a=*
Pin-Priority: -10
PIN
echo 'APT::Install-Recommends "false";' > "$R/etc/apt/apt.conf.d/99saviarde-norecommends"
echo saviarde > "$R/etc/hostname"
echo "bootstrap ok"
