#!/bin/bash
# Шаг 2: все пакеты системы
set -euo pipefail
cd "$(dirname "$0")"; . ./lib.sh
trap chroot_umount EXIT
chroot_mount

# Репозиторий Mozilla (Firefox .deb без snap)
install -d -m 0755 $R/etc/apt/keyrings
curl -fsSL https://packages.mozilla.org/apt/repo-signing-key.gpg -o $R/etc/apt/keyrings/packages.mozilla.org.asc
cat > $R/etc/apt/sources.list.d/mozilla.sources <<SRC
Types: deb
URIs: https://packages.mozilla.org/apt
Suites: mozilla
Components: main
Signed-By: /etc/apt/keyrings/packages.mozilla.org.asc
SRC
cat > $R/etc/apt/preferences.d/mozilla.pref <<PIN
Package: *
Pin: origin packages.mozilla.org
Pin-Priority: 1000

Package: firefox*
Pin: release o=Ubuntu
Pin-Priority: -1
PIN

inchroot apt-get update
inchroot apt-get -y install apt-utils ca-certificates locales tzdata curl wget gnupg
# локали
sed -i 's/^# *\(ru_RU.UTF-8\)/\1/; s/^# *\(uk_UA.UTF-8\)/\1/; s/^# *\(en_US.UTF-8\)/\1/' $R/etc/locale.gen
grep -q '^ru_RU.UTF-8' $R/etc/locale.gen || printf 'ru_RU.UTF-8 UTF-8\nuk_UA.UTF-8 UTF-8\nen_US.UTF-8 UTF-8\n' >> $R/etc/locale.gen
inchroot locale-gen
printf 'LANG=ru_RU.UTF-8\nLANGUAGE=ru:en\n' > $R/etc/default/locale
ln -sf /usr/share/zoneinfo/Europe/Kyiv $R/etc/localtime; echo Europe/Kyiv > $R/etc/timezone

PKGS=(
 # ядро, загрузка, live
 linux-generic linux-firmware intel-microcode iucode-tool initramfs-tools
 casper discover laptop-detect os-prober
 grub-pc grub-efi-amd64-bin grub-efi-amd64-signed shim-signed efibootmgr grub2-common
 plymouth plymouth-theme-spinner plymouth-label
 systemd-sysv systemd-timesyncd systemd-zram-generator dbus-x11 udisks2 upower policykit-1 polkitd pkexec
 sudo bash-completion nano less rsync cryptsetup lvm2 dosfstools ntfs-3g exfatprogs e2fsprogs btrfs-progs mtools
 smartmontools zenity pciutils usbutils lshw hdparm gddrescue
 # графика
 xserver-xorg-core xserver-xorg-input-libinput xserver-xorg-video-fbdev xserver-xorg-video-vesa xserver-xorg-video-qxl
 x11-xserver-utils x11-utils xinit xdotool
 libgl1-mesa-dri mesa-utils mesa-va-drivers i965-va-driver vainfo
 # вход
 lightdm slick-greeter light-locker accountsservice
 # XFCE
 xfce4-session xfwm4 xfdesktop4 xfce4-panel xfce4-settings xfconf xfce4-appfinder xfce4-notifyd
 xfce4-power-manager xfce4-power-manager-plugins xfce4-pulseaudio-plugin xfce4-xkb-plugin
 xfce4-whiskermenu-plugin xfce4-clipman-plugin
 xfce4-screenshooter xfce4-taskmanager xfce4-terminal mousepad ristretto tumbler ffmpegthumbnailer
 thunar thunar-volman thunar-archive-plugin thunar-media-tags-plugin xarchiver 7zip unrar-free zip unzip
 gvfs gvfs-backends gvfs-fuse libmtp-runtime
 xdg-user-dirs xdg-user-dirs-gtk xdg-utils desktop-file-utils shared-mime-info
 gnome-keyring libpam-gnome-keyring seahorse at-spi2-core
 gtk2-engines-murrine gtk2-engines-pixbuf adwaita-icon-theme gnome-themes-extra papirus-icon-theme
 python3-gi gir1.2-gtk-3.0 libnotify-bin
 # звук
 pipewire pipewire-pulse pipewire-alsa wireplumber alsa-utils pavucontrol dbus-user-session rtkit alsa-ucm-conf cups-pk-helper gstreamer1.0-alsa usb-modeswitch fonts-liberation2 fonts-crosextra-carlito fonts-crosextra-caladea libcanberra-gtk3-module
 # сеть, bt, печать
 network-manager network-manager-gnome network-manager-openvpn-gnome wpasupplicant wireless-regdb iw rfkill
 bluez blueman
 cups cups-filters cups-bsd system-config-printer printer-driver-gutenprint hplip
 avahi-daemon libnss-mdns
 # шрифты
 fonts-noto-core fonts-noto-mono fonts-noto-color-emoji fonts-dejavu-core
 # приложения
 firefox firefox-l10n-ru firefox-l10n-uk
 gnome-calculator simplescreenrecorder drawing atril celluloid mpv cheese gnome-disk-utility timeshift
 gstreamer1.0-libav gstreamer1.0-plugins-good gstreamer1.0-plugins-bad gstreamer1.0-plugins-ugly gstreamer1.0-vaapi gstreamer1.0-pipewire libavcodec-extra
 libreoffice-writer libreoffice-calc libreoffice-impress libreoffice-gtk3 libreoffice-style-colibre
 libreoffice-l10n-ru libreoffice-l10n-uk libreoffice-help-ru hunspell-ru hunspell-uk hunspell-en-us hyphen-ru
 gnome-software gnome-software-plugin-flatpak flatpak
 update-manager update-notifier unattended-upgrades software-properties-gtk
 # производительность
 policykit-1-gnome xdg-desktop-portal xdg-desktop-portal-gtk qt5-gtk-platformtheme
 tlp tlp-rdw earlyoom thermald irqbalance
 # установщик
 plank dconf-cli
 calamares squashfs-tools qttranslations5-l10n qml-module-qtquick2 qml-module-qtquick-window2
 # языковая поддержка
 language-pack-ru language-pack-uk language-pack-gnome-ru language-pack-gnome-uk
)
inchroot apt-get -y install "${PKGS[@]}"
inchroot apt-get -y purge snapd 2>/dev/null || true
inchroot apt-get -y full-upgrade
# убрать тяжёлое, подтянутое зависимостями
inchroot apt-get -y purge gnome-shell gnome-shell-common mutter-common mutter-common-bin libmutter-14-0 gir1.2-mutter-14 gnome-software-plugin-snap geoclue-2.0 2>/dev/null || true
inchroot apt-get -y autoremove --purge
echo "packages ok"
