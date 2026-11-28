#!/bin/bash
# Быстрый предпросмотр рабочего стола SAVIARDE из chroot на Xvfb :10 (1366x768)
. /home/user/saviarde/build/lib.sh
case "$1" in
start)
  chroot_mount
  mkdir -p $R/tmp/.X11-unix; mountpoint -q $R/tmp/.X11-unix || mount --bind /tmp/.X11-unix $R/tmp/.X11-unix
  pgrep -f "Xvfb :10" >/dev/null || (Xvfb :10 -screen 0 1366x768x24 +extension GLX +extension RANDR >/dev/null 2>&1 &)
  sleep 1
  rm -rf $R/tmp/demohome; mkdir -p $R/tmp/demohome; cp -a $R/etc/skel/. $R/tmp/demohome/
  mkdir -p $R/tmp/demorun; chmod 700 $R/tmp/demorun
  chroot $R env -i DISPLAY=:10 HOME=/tmp/demohome USER=root LANG=ru_RU.UTF-8 LANGUAGE=ru:en XDG_RUNTIME_DIR=/tmp/demorun \
    PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin XDG_CURRENT_DESKTOP=XFCE QT_QPA_PLATFORMTHEME=gtk3 \
    dbus-run-session -- startxfce4 >/tmp/claude-0/preview.log 2>&1 &
  ;;
shot) DISPLAY=:10 xwd -root -silent | convert xwd:- "$2" ;;
stop)
  pkill -f "dbus-run-session -- startxfce4"; sleep 1
  for p in xfce4-session xfwm4 xfce4-panel xfdesktop plank picom xfsettingsd Thunar thunar wrapper-2.0 xfce4-notifyd nm-applet light-locker polkit-gnome-authentication-agent-1 xfce4-power-manager update-notifier pipewire wireplumber; do pkill -x $p 2>/dev/null; done
  # добить все процессы, запущенные внутри chroot
  for pp in /proc/[0-9]*; do [ "$(readlink $pp/root 2>/dev/null)" = "$R" ] && kill -9 ${pp#/proc/} 2>/dev/null; done
  fusermount -u $R/tmp/demorun/gvfs 2>/dev/null; umount -l $R/tmp/demorun/gvfs 2>/dev/null
  sleep 1; umount $R/tmp/.X11-unix 2>/dev/null; rm -rf $R/tmp/demohome $R/tmp/demorun; chroot_umount ;;
esac
