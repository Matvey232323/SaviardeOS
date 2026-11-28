#!/bin/bash
# Шаг 4: очистка и сборка гибридного ISO (BIOS + UEFI)
set -euo pipefail
cd "$(dirname "$0")"; . ./lib.sh
OUT=/srv/saviarde/out; ISO=/srv/saviarde/iso
mkdir -p $OUT
trap chroot_umount EXIT
chroot_mount

if [ "${SKIP_SQUASH:-0}" != 1 ]; then
# --- очистка системы ---
inchroot apt-get clean
rm -f $R/etc/apt/apt.conf.d/99saviarde-norecommends
for m in $(mount | awk '{print $3}' | grep "^$R/tmp"); do umount -l $m; done
rm -rf $R/tmp/* $R/var/tmp/* $R/var/lib/apt/lists/* $R/var/cache/apt/*.bin
find $R/var/log -type f -exec truncate -s0 {} +
rm -f $R/root/.bash_history
: > $R/etc/machine-id; rm -f $R/var/lib/dbus/machine-id
: > $R/etc/resolv.conf
inchroot update-initramfs -u -k all
# прокси сборки — убрать (в последнюю очередь, после всех apt)
rm -f $R/etc/apt/apt.conf.d/00build-proxy $R/etc/apt/build-proxy-ca.crt $R/usr/sbin/policy-rc.d
chroot_umount; trap - EXIT

# --- дерево ISO ---
rm -rf $ISO/boot; mkdir -p $ISO/casper $ISO/boot/grub $ISO/.disk
rm -f $ISO/casper/filesystem.squashfs
K=$(ls $R/boot/vmlinuz-* | sort -V | tail -1); I=$(ls $R/boot/initrd.img-* | sort -V | tail -1)
cp "$K" $ISO/casper/vmlinuz; cp "$I" $ISO/casper/initrd
chroot $R dpkg-query -W --showformat='${Package} ${Version}\n' > $ISO/casper/filesystem.manifest
echo "SAVIARDE 1.0 \"noble\" - amd64 ($(date +%Y%m%d))" > $ISO/.disk/info
touch $ISO/.disk/base_installable; echo full_cd/single > $ISO/.disk/cd_type
mksquashfs $R $ISO/casper/filesystem.squashfs -noappend -comp zstd -Xcompression-level 19 -b 1M \
  -wildcards -e 'proc/*' -e 'sys/*' -e 'run/*' -e 'tmp/*' -e 'var/tmp/*' 2>&1 | tail -n 3
printf '%s' "$(du -sx --block-size=1 $R | cut -f1)" > $ISO/casper/filesystem.size
else trap - EXIT; chroot_umount; fi

# --- GRUB: тема и меню ---
T=$ISO/boot/grub/themes/saviarde; mkdir -p $T
cp /home/user/saviarde/overlay/usr/share/saviarde/grub-bg.png $T/background.png
rsvg-convert -h 34 /home/user/saviarde/assets/logo-full-light.svg -o $T/logo.png
grub-mkfont -s 16 -n "Geist Regular 16" -o $T/inter-16.pf2 $R/usr/share/fonts/truetype/saviarde/Geist.ttf
grub-mkfont -s 13 -n "Geist Regular 13" -o $T/inter-13.pf2 $R/usr/share/fonts/truetype/saviarde/Geist.ttf
cat > $T/theme.txt <<TH
desktop-image: "background.png"
desktop-color: "#111111"
title-text: ""
message-font: "Geist Regular 13"
message-color: "#8a857e"
terminal-font: "Geist Regular 16"
terminal-left: "0"
terminal-top: "0"
terminal-width: "100%"
terminal-height: "100%"
terminal-border: "0"

+ image {
  left = 50%-80
  top = 24%
  file = "logo.png"
}
+ boot_menu {
  left = 50%-260
  top = 38%
  width = 520
  height = 300
  item_font = "Geist Regular 16"
  item_color = "#bdb8b0"
  selected_item_color = "#d9a35c"
  item_height = 34
  item_padding = 10
  item_spacing = 4
  item_icon_space = 0
  icon_width = 0
  icon_height = 0
  scrollbar = false
}
+ progress_bar {
  id = "__timeout__"
  left = 50%-130
  top = 38%+300
  width = 260
  height = 2
  show_text = false
  text = ""
  fg_color = "#d9a35c"
  bg_color = "#2a2a2a"
  border_color = "#2a2a2a"
}
+ label {
  left = 0
  top = 100%-48
  width = 100%
  align = "center"
  color = "#6f6b66"
  font = "Geist Regular 13"
  text = "↑ ↓ — выбор,  Enter — запуск,  e — параметры"
}
TH
cat > $ISO/boot/grub/grub.cfg <<'GC'
set default=0
set timeout=8
set timeout_style=menu
insmod all_video
insmod gfxterm
insmod png
loadfont unicode
set gfxmode=1366x768,1280x800,1024x768,auto
if [ "$grub_platform" = "efi" ]; then set gfxmode=auto; fi
set gfxpayload=keep
terminal_output gfxterm
set lang=ru_RU
if loadfont /boot/grub/themes/saviarde/inter-16.pf2 ; then
  loadfont /boot/grub/themes/saviarde/inter-13.pf2
  set theme=/boot/grub/themes/saviarde/theme.txt
fi
set menu_color_normal=light-gray/black
set menu_color_highlight=yellow/black

menuentry "Запустить SAVIARDE" --class saviarde {
  linux /casper/vmlinuz boot=casper locale=ru_RU.UTF-8 quiet splash ---
  initrd /casper/initrd
}
menuentry "Запустить с сохранением настроек (флешка Ventoy)" --class saviarde {
  linux /casper/vmlinuz boot=casper persistent locale=ru_RU.UTF-8 quiet splash ---
  initrd /casper/initrd
}
menuentry "Загрузить в оперативную память (toram)" --class saviarde {
  linux /casper/vmlinuz boot=casper toram locale=ru_RU.UTF-8 quiet splash ---
  initrd /casper/initrd
}
menuentry "Безопасный режим (nomodeset)" --class saviarde {
  linux /casper/vmlinuz boot=casper nomodeset locale=ru_RU.UTF-8 ---
  initrd /casper/initrd
}
if [ "$grub_platform" = "efi" ]; then
  menuentry "Настройки UEFI" { fwsetup }
fi
menuentry "Перезагрузить" { reboot }
menuentry "Выключить" { halt }
GC

# --- контрольные суммы для проверки носителя (casper-md5check) ---
(cd $ISO && find . -type f ! -name md5sum.txt ! -path './boot/*' -print0 | xargs -0 md5sum > md5sum.txt)

# --- гибридный ISO ---
rm -f $OUT/saviarde-1.0-amd64.iso
grub-mkrescue -o $OUT/saviarde-1.0-amd64.iso $ISO -- -volid SAVIARDE 2>&1 | tail -n 3
cd $OUT && sha256sum saviarde-1.0-amd64.iso > saviarde-1.0-amd64.iso.sha256
ls -la $OUT; echo "iso ok"
