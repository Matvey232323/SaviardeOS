#!/bin/bash
# Шаг 3: оформление, настройки, брендинг SAVIARDE
set -euo pipefail
cd "$(dirname "$0")"; . ./lib.sh
HERE=$(pwd); TOP=$(dirname "$HERE")
trap chroot_umount EXIT
chroot_mount
[ -n "$(ls -A $R/var/lib/apt/lists 2>/dev/null | grep -v lock)" ] || inchroot apt-get update >/dev/null

# 1. Собранное из исходников: picom v12, docklike, тема, значки, курсор
cp -a /srv/saviarde/picom-stage/usr/. $R/usr/
# Dock: Plank с патчем SAVIARDE (отступ от края экрана, BottomMargin) поверх пакета
inchroot apt-get -y install plank >/dev/null
install -m755 /srv/saviarde/plank-stage/usr/bin/plank $R/usr/bin/plank
install -m644 /srv/saviarde/plank-stage/usr/lib/x86_64-linux-gnu/libplank.so.1.0.0 $R/usr/lib/x86_64-linux-gnu/libplank.so.1.0.0
cp -a /srv/saviarde/plank-stage/usr/lib/x86_64-linux-gnu/plank/docklets/*.so $R/usr/lib/x86_64-linux-gnu/plank/docklets/
inchroot apt-mark hold plank libplank1 libplank-common >/dev/null
# Тема окон (WhiteSur Dark, янтарный акцент) под именем Saviarde-Dark
rm -rf $R/usr/share/themes/Saviarde-Dark $R/usr/share/themes/Saviarde-Dark-hdpi $R/usr/share/themes/Saviarde-Dark-xhdpi
cp -a /srv/saviarde/ws-stage/WhiteSur-Dark-orange $R/usr/share/themes/Saviarde-Dark
cp -a /srv/saviarde/ws-stage/WhiteSur-Dark-orange-hdpi $R/usr/share/themes/Saviarde-Dark-hdpi
cp -a /srv/saviarde/ws-stage/WhiteSur-Dark-orange-xhdpi $R/usr/share/themes/Saviarde-Dark-xhdpi
sed -i 's/^Name=.*/Name=Saviarde-Dark/; s/^GtkTheme=.*/GtkTheme=Saviarde-Dark/; s/^MetacityTheme=.*/MetacityTheme=Saviarde-Dark/; s/^IconTheme=.*/IconTheme=Saviarde/; s/^CursorTheme=.*/CursorTheme=Saviarde-Cursor/' $R/usr/share/themes/Saviarde-Dark/index.theme
# старые темы предыдущего дизайна — убрать
rm -rf $R/usr/share/icons/Fluent-yellow $R/usr/share/icons/Fluent-yellow-dark $R/usr/share/icons/Fluent-yellow-light $R/usr/share/icons/Bibata-Modern-Classic
# Значки: собственное семейство SAVIARDE (генерируется из assets/gen/build_icons.py)
rm -rf $R/usr/share/icons/WhiteSur $R/usr/share/icons/WhiteSur-dark $R/usr/share/icons/WhiteSur-light $R/usr/share/icons/Saviarde
/srv/saviarde/venv/bin/python "$TOP/assets/gen/build_icons.py" $R/usr/share/icons >/dev/null
inchroot apt-get -y purge papirus-icon-theme >/dev/null 2>&1 || true
# Курсор: собственный SAVIARDE (assets/gen/cursors.py)
rm -rf $R/usr/share/icons/macOS $R/usr/share/icons/Saviarde-Cursor
/srv/saviarde/venv/bin/python "$TOP/assets/gen/cursors.py" $R/usr/share/icons >/dev/null
# Рамки окон: собственные (assets/gen/xfwm4_theme.py) — заменяют рамки WhiteSur
/srv/saviarde/venv/bin/python "$TOP/assets/gen/xfwm4_theme.py" $R/usr/share/themes >/dev/null  # + кнопки GTK3/GTK4
rm -rf $R/usr/share/themes/Saviarde-Dark-hdpi $R/usr/share/themes/Saviarde-Dark-xhdpi
# зависимости picom во время работы
inchroot apt-get -y install libconfig9 libev4 libxcb-damage0 libxcb-composite0 libxcb-present0 libxcb-render-util0 libxcb-image0 libxcb-util1 libepoxy0 libpcre2-8-0 >/dev/null

# 1б. Пакеты, добавленные после первой сборки (идемпотентно)
inchroot apt-get -y install plank dconf-cli squashfs-tools qttranslations5-l10n qml-module-qtquick2 qml-module-qtquick-window2 dbus-user-session rtkit alsa-ucm-conf cups-pk-helper gstreamer1.0-alsa usb-modeswitch fonts-liberation2 fonts-crosextra-carlito fonts-crosextra-caladea libcanberra-gtk3-module >/dev/null

# 2. Оверлей с настройками
rm -rf $R/usr/share/plymouth/themes/saviarde $R/usr/local/share/applications
# убранный трейлер-знакомство
rm -f $R/usr/local/bin/saviarde-welcome $R/usr/share/applications/saviarde-welcome.desktop $R/etc/saviarde/welcome-input.conf
rm -rf $R/usr/share/saviarde/welcome
rm -f $R/usr/share/sounds/saviarde/*.oga $R/etc/saviarde/startup-sound
rsync -a --no-owner --no-group "$TOP/overlay/" "$R/"
chown -R root:root $R/etc/skel $R/etc/calamares $R/usr/local $R/usr/share/saviarde $R/usr/share/backgrounds/saviarde
chmod 755 $R/usr/local/bin/*
rm -f $R/usr/lib/x86_64-linux-gnu/xfce4/panel/plugins/libdocklike.so $R/usr/share/xfce4/panel/plugins/docklike.desktop $R/etc/xdg/xfce4/panel/docklike.rc
chmod 440 $R/etc/sudoers.d/* 2>/dev/null || true

# 3. Обои по умолчанию даже для неизвестного монитора: подменить стандартный фон xfdesktop
if ! inchroot dpkg-divert --list | grep -q xfce-shapes.svg; then
  inchroot dpkg-divert --local --rename --add /usr/share/backgrounds/xfce/xfce-shapes.svg
fi
ln -sf /usr/share/backgrounds/saviarde/saviarde-dunes.png $R/usr/share/backgrounds/xfce/xfce-shapes.svg
# выбор обоев в «Параметрах» — ссылки в стандартной папке
for f in $R/usr/share/backgrounds/saviarde/*.png; do ln -sf /usr/share/backgrounds/saviarde/$(basename $f) $R/usr/share/backgrounds/xfce/$(basename $f); done

# 4. «О системе»: имя SAVIARDE (ID остаётся ubuntu — для совместимости обновлений)
if ! inchroot dpkg-divert --list | grep -q /usr/lib/os-release; then
  inchroot dpkg-divert --local --rename --add /usr/lib/os-release
fi
cat > $R/usr/lib/os-release <<OS
PRETTY_NAME="SAVIARDE 1.0"
NAME="SAVIARDE"
VERSION_ID="1.0"
VERSION="1.0 (на базе Ubuntu 24.04 LTS)"
VERSION_CODENAME=noble
ID=ubuntu
ID_LIKE=debian
HOME_URL="https://github.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
UBUNTU_CODENAME=noble
LOGO=saviarde
OS
ln -sf ../usr/lib/os-release $R/etc/os-release
printf 'SAVIARDE 1.0 \\n \\l\n\n' > $R/etc/issue
echo "SAVIARDE 1.0" > $R/etc/issue.net

# 5. Экран загрузки
inchroot update-alternatives --install /usr/share/plymouth/themes/default.plymouth default.plymouth /usr/share/plymouth/themes/saviarde/saviarde.plymouth 200
inchroot update-alternatives --set default.plymouth /usr/share/plymouth/themes/saviarde/saviarde.plymouth

# 6. Курсор по умолчанию
mkdir -p $R/usr/share/icons/default
printf '[Icon Theme]\nInherits=Saviarde-Cursor\n' > $R/usr/share/icons/default/index.theme
inchroot update-alternatives --install /usr/share/icons/default/index.theme x-cursor-theme /usr/share/icons/Saviarde-Cursor/cursor.theme 90 2>/dev/null || true

# 7. Шрифты по умолчанию: Geist / Geist Mono (OFL) — системный шрифт SAVIARDE
inchroot apt-get -y purge fonts-inter fonts-jetbrains-mono >/dev/null 2>&1 || true
mkdir -p $R/etc/fonts/conf.d
cat > $R/etc/fonts/local.conf <<FC
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <alias><family>sans-serif</family><prefer><family>Geist</family><family>Noto Sans</family><family>Noto Color Emoji</family></prefer></alias>
  <alias><family>serif</family><prefer><family>Noto Serif</family><family>Noto Color Emoji</family></prefer></alias>
  <alias><family>monospace</family><prefer><family>Geist Mono</family><family>Noto Sans Mono</family><family>Noto Color Emoji</family></prefer></alias>
  <alias><family>Segoe UI</family><prefer><family>Geist</family></prefer></alias>
  <alias><family>Inter</family><prefer><family>Geist</family></prefer></alias>
  <alias><family>SF Pro Text</family><prefer><family>Geist</family></prefer></alias>
  <alias><family>system-ui</family><prefer><family>Geist</family></prefer></alias>
  <match target="font"><edit name="hintstyle" mode="assign"><const>hintslight</const></edit><edit name="rgba" mode="assign"><const>rgb</const></edit><edit name="lcdfilter" mode="assign"><const>lcddefault</const></edit></match>
  <alias><family>Arial</family><prefer><family>Noto Sans</family></prefer></alias>
  <alias><family>Times New Roman</family><prefer><family>Noto Serif</family></prefer></alias>
</fontconfig>
FC

# 8. Язык, раскладки, время
printf 'LANG=ru_RU.UTF-8\nLANGUAGE=ru:en\n' > $R/etc/default/locale
cat > $R/etc/default/keyboard <<KB
XKBMODEL="pc105"
XKBLAYOUT="us,ru,ua"
XKBVARIANT=",,"
XKBOPTIONS="grp:alt_shift_toggle,grp:win_space_toggle"
BACKSPACE="guess"
KB
ln -sf /usr/share/zoneinfo/Europe/Kyiv $R/etc/localtime; echo Europe/Kyiv > $R/etc/timezone

# 9. Live-сессия (casper)
cat > $R/etc/casper.conf <<CC
export USERNAME="user"
export USERFULLNAME="Пользователь"
export HOST="saviarde"
export BUILD_SYSTEM="Ubuntu"
export FLAVOUR="SAVIARDE"
CC

# 10. Flathub для «Магазина приложений»
mkdir -p $R/etc/flatpak/remotes.d
curl -fsSL https://dl.flathub.org/repo/flathub.flatpakrepo -o $R/etc/flatpak/remotes.d/flathub.flatpakrepo

# 11. Автозапуск: убрать лишние фоновые процессы (экономия ОЗУ)
for a in org.gnome.Software ubuntu-advantage-notification print-applet xscreensaver blueman update-notifier; do
  f=$R/etc/xdg/autostart/$a.desktop
  [ -f "$f" ] && { grep -q '^Hidden=true' "$f" || echo 'Hidden=true' >> "$f"; }
done

# 12. Службы
inchroot systemctl enable earlyoom tlp thermald NetworkManager lightdm >/dev/null 2>&1 || true
for s in ModemManager NetworkManager-wait-online cups-browsed apport whoopsie kerneloops unattended-upgrades; do
  inchroot systemctl disable $s >/dev/null 2>&1 || true
done
inchroot systemctl mask ModemManager >/dev/null 2>&1 || true
# автообновления безопасности
cat > $R/etc/apt/apt.conf.d/20auto-upgrades <<AU
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
APT::Periodic::AutocleanInterval "7";
AU

# 12б. Прошивки для серверного/чужого железа (см. /etc/dpkg/dpkg.cfg.d/90-saviarde-firmware)
for d in nvidia mellanox mrvl/prestera qcom qed netronome dpaa2 cxgb4 bnx2x liquidio; do rm -rf $R/usr/lib/firmware/$d; done

# 12в. Приветствие в консоли: SAVIARDE вместо рекламы Ubuntu Pro
for f in 10-help-text 50-motd-news 85-fwupd 88-esm-announce 91-contract-ua-esm-status 91-release-upgrade 95-hwe-eol 98-fsck-at-reboot 98-reboot-required; do
  [ -e $R/etc/update-motd.d/$f ] && chmod -x $R/etc/update-motd.d/$f
done
cat > $R/etc/update-motd.d/00-header <<'MOTD'
#!/bin/sh
printf "Добро пожаловать в SAVIARDE 1.0 (%s %s)\n" "$(uname -o)" "$(uname -r)"
MOTD
chmod +x $R/etc/update-motd.d/00-header
[ -e $R/etc/default/motd-news ] && sed -i 's/^ENABLED=.*/ENABLED=0/' $R/etc/default/motd-news
rm -f $R/etc/legal

# 13. Кэши
inchroot glib-compile-schemas /usr/share/glib-2.0/schemas
inchroot dconf update
for d in hicolor Saviarde; do inchroot gtk-update-icon-cache -f -q /usr/share/icons/$d 2>/dev/null || true; done
inchroot fc-cache -f >/dev/null
inchroot update-desktop-database -q /usr/share/applications /usr/local/share/applications 2>/dev/null || true
inchroot ldconfig
echo "customize ok"
