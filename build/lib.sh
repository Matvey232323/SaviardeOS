# общие функции: монтирование chroot
R=/srv/saviarde/chroot
chroot_mount() {
  mountpoint -q $R/proc || mount -t proc proc $R/proc
  mountpoint -q $R/sys  || mount -t sysfs sys $R/sys
  mountpoint -q $R/dev  || mount --bind /dev $R/dev
  mountpoint -q $R/dev/pts || mount --bind /dev/pts $R/dev/pts
  mountpoint -q $R/run  || mount -t tmpfs tmpfs $R/run
  cp -L /etc/resolv.conf $R/etc/resolv.conf 2>/dev/null || true
  # прокси облака для apt внутри chroot
  if [ -n "${HTTPS_PROXY:-${https_proxy:-}}" ]; then
    P="${HTTPS_PROXY:-$https_proxy}"
    cp /root/.ccr/ca-bundle.crt $R/etc/apt/build-proxy-ca.crt
    printf 'Acquire::https::Proxy "%s";\nAcquire::https::CaInfo "/etc/apt/build-proxy-ca.crt";\n' "$P" > $R/etc/apt/apt.conf.d/00build-proxy
  fi
  printf '#!/bin/sh\nexit 101\n' > $R/usr/sbin/policy-rc.d; chmod +x $R/usr/sbin/policy-rc.d
}
chroot_umount() {
  for m in run dev/pts dev sys proc; do umount -l $R/$m 2>/dev/null || true; done
}
inchroot() { chroot $R /usr/bin/env -i HOME=/root TERM=xterm PATH=/usr/sbin:/usr/bin:/sbin:/bin DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8 https_proxy="${HTTPS_PROXY:-}" CURL_CA_BUNDLE=/etc/apt/build-proxy-ca.crt "$@"; }
