#!/usr/bin/env python3
# Сборка темы значков «Saviarde»: python build_icons.py <out_dir>
import os, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
from icons_symbolic import *
from icons_objects import *
from icons_apps import *

OUT = os.path.join(sys.argv[1], 'Saviarde')
shutil.rmtree(OUT, ignore_errors=True)
DIRS = {
    'apps': 'Applications', 'categories': 'Categories', 'places': 'Places', 'devices': 'Devices',
    'mimetypes': 'MimeTypes', 'status': 'Status', 'actions': 'Actions', 'emblems': 'Emblems', 'panel': 'Status',
}
for d in DIRS:
    os.makedirs(f'{OUT}/{d}/scalable', exist_ok=True)
    os.makedirs(f'{OUT}/{d}/symbolic', exist_ok=True)


def write(rel, svg):
    p = f'{OUT}/{rel}.svg'
    with open(p, 'w') as f:
        f.write(svg)


def link(ctx, name, target):
    """target: имя файла в том же каталоге ctx/scalable."""
    p = f'{OUT}/{ctx}/scalable/{name}.svg'
    if os.path.lexists(p) or name == target:
        return
    os.symlink(f'{target}.svg', p)


# ---- 1. значки программ (плитки)
for n, (fn, col) in APPS.items():
    ctx = 'categories' if n.startswith('cat-') else 'apps'
    write(f'{ctx}/scalable/{n}', tile_svg(fn(), col))
write('apps/scalable/saviarde', open('/home/user/saviarde/assets/icon-tile.svg').read())
write('apps/scalable/saviarde-start', open('/home/user/saviarde/assets/start-button.svg').read())

APP_ALIASES = {
    'saviarde-files': ['org.xfce.thunar', 'thunar', 'Thunar', 'org.xfce.filemanager', 'system-file-manager', 'file-manager', 'org.gnome.Nautilus', 'xfce-filemanager'],
    'saviarde-computer': ['saviarde-this-pc'],
    'saviarde-settings': ['org.xfce.settings.manager', 'xfce4-settings-manager', 'preferences-desktop', 'preferences-system', 'gnome-control-center', 'systemsettings'],
    'saviarde-appcenter': ['org.gnome.Software', 'gnome-software', 'software-store', 'system-software-install', 'softwarecenter', 'plasmadiscover'],
    'saviarde-browser': ['firefox', 'firefox-esr', 'org.xfce.webbrowser', 'web-browser', 'internet-web-browser', 'browser'],
    'saviarde-writer': ['libreoffice-writer', 'libreoffice-startcenter', 'x-office-document-app', 'accessories-text-editor-doc'],
    'saviarde-calc': ['libreoffice-calc'],
    'saviarde-impress': ['libreoffice-impress', 'libreoffice-draw'],
    'saviarde-notepad': ['org.xfce.mousepad', 'mousepad', 'accessories-text-editor', 'text-editor', 'gedit', 'org.gnome.TextEditor'],
    'saviarde-calculator': ['org.gnome.Calculator', 'gnome-calculator', 'accessories-calculator', 'calc'],
    'saviarde-photos': ['org.xfce.ristretto', 'ristretto', 'image-viewer', 'eog', 'org.gnome.eog', 'shotwell'],
    'saviarde-paint': ['com.github.maoschanz.drawing', 'drawing', 'pinta', 'gimp', 'kolourpaint'],
    'saviarde-player': ['io.github.celluloid_player.Celluloid', 'celluloid', 'mpv', 'vlc', 'totem', 'multimedia-video-player', 'parole', 'applications-multimedia-player'],
    'saviarde-snip': ['org.xfce.screenshooter', 'xfce4-screenshooter', 'applets-screenshooter', 'accessories-screenshot', 'gnome-screenshot'],
    'saviarde-recorder': ['simplescreenrecorder', 'com.obsproject.Studio', 'kazam', 'screen-recorder'],
    'saviarde-taskmanager': ['org.xfce.taskmanager', 'xfce4-taskmanager', 'utilities-system-monitor', 'gnome-system-monitor', 'org.gnome.SystemMonitor'],
    'saviarde-pdf': ['atril', 'evince', 'org.gnome.Evince', 'okular', 'application-pdf-viewer'],
    'saviarde-camera': ['org.gnome.Cheese', 'cheese', 'guvcview', 'camera-app'],
    'saviarde-terminal': ['org.xfce.terminal', 'org.xfce.terminalemulator', 'xfce4-terminal', 'utilities-terminal', 'terminal', 'org.gnome.Terminal', 'gnome-terminal'],
    'saviarde-disks': ['org.gnome.DiskUtility', 'gnome-disks', 'drive-harddisk-app', 'gparted', 'usb-creator-gtk'],
    'saviarde-restore': ['timeshift', 'timeshift-gtk', 'deja-dup', 'backup'],
    'saviarde-update': ['system-software-update', 'update-manager', 'software-update-available-app', 'mintupdate'],
    'saviarde-sources': ['software-properties', 'software-properties-gtk', 'jockey', 'livepatch', 'preferences-desktop-peripherals'],
    'saviarde-bluetooth': ['blueman', 'blueman-device', 'bluetooth-app', 'preferences-system-bluetooth'],
    'saviarde-network': ['preferences-system-network', 'nm-device-wireless-app', 'network-manager', 'nm-connection-editor', 'org.gnome.Settings-network'],
    'saviarde-sound': ['multimedia-volume-control', 'pavucontrol', 'org.pulseaudio.pavucontrol', 'xfce4-pulseaudio-plugin', 'audio-volume-app'],
    'saviarde-printer': ['printer-app', 'system-config-printer', 'printer-setup'],
    'saviarde-archive': ['xarchiver', 'file-roller', 'org.gnome.FileRoller', 'ark', 'engrampa'],
    'saviarde-clipboard': ['xfce4-clipman-plugin', 'clipman', 'edit-paste-app'],
    'saviarde-appearance': ['org.xfce.settings.appearance', 'preferences-desktop-theme', 'preferences-desktop-personal', 'preferences-desktop-wallpaper-app', 'org.xfce.xfdesktop', 'xfdesktop'],
    'saviarde-display': ['org.xfce.settings.display', 'preferences-desktop-display-app', 'display'],
    'saviarde-keyboard': ['org.xfce.settings.keyboard', 'preferences-desktop-keyboard-app', 'input-keyboard-app', 'org.xfce.panel.xkb'],
    'saviarde-mouse': ['org.xfce.settings.mouse', 'preferences-desktop-peripherals-app', 'input-mouse-app'],
    'saviarde-power': ['org.xfce.powermanager', 'xfce4-power-manager-settings', 'battery-app', 'preferences-system-power'],
    'saviarde-notifications': ['org.xfce.notification', 'xfce4-notifyd', 'preferences-system-notifications-app'],
    'saviarde-session': ['org.xfce.session', 'xfce4-session', 'xfsm-logout', 'preferences-system-session'],
    'saviarde-default-apps': ['org.xfce.settings.default-applications', 'preferences-desktop-default-applications'],
    'saviarde-accessibility': ['org.xfce.settings.accessibility', 'preferences-desktop-accessibility'],
    'saviarde-workspaces': ['org.xfce.workspaces', 'org.xfce.panel.pager', 'preferences-desktop-workspaces'],
    'saviarde-panel': ['org.xfce.panel', 'xfce4-panel', 'org.xfce.panel.separator', 'org.xfce.panel.launcher', 'org.xfce.panel.systray',
                       'org.xfce.panel.tasklist', 'org.xfce.panel.windowmenu', 'org.xfce.panel.actions', 'org.xfce.panel.directorymenu',
                       'org.xfce.panel.showdesktop', 'org.xfce.panel.clock', 'plank'],
    'saviarde-windows': ['org.xfce.xfwm4', 'xfwm4', 'preferences-system-windows'],
    'saviarde-windows-tweaks': ['org.xfce.xfwm4-tweaks', 'xfwm4-tweaks', 'org.xfce.terminal-settings'],
    'saviarde-color': ['org.xfce.settings.color', 'preferences-color'],
    'saviarde-editor': ['org.xfce.settings.editor', 'dconf-editor', 'kde-frameworks'],
    'saviarde-effects': ['desktop-effects', 'compton', 'picom', 'preferences-desktop-effects', 'preferences-desktop-screensaver'],
    'saviarde-allapps': ['view-app-grid-app', 'org.xfce.panel.applicationsmenu', 'org.xfce.panel.whiskermenu', 'applications-all', 'start-here', 'distributor-logo'],
    'saviarde-run': ['org.xfce.appfinder', 'xfce4-appfinder', 'system-run', 'gnome-run'],
    'saviarde-keys': ['org.gnome.seahorse.Application', 'seahorse', 'kwalletmanager', 'password-manager', 'dialog-password-app'],
    'saviarde-mail': ['org.xfce.mailreader', 'thunderbird', 'mail-client', 'internet-mail', 'evolution'],
    'saviarde-security': ['security-medium-app', 'org.gnome.Settings-privacy', 'preferences-system-privacy'],
    'saviarde-install': ['calamares', 'ubiquity', 'system-installer'],
    'cat-internet': ['map-globe'],
}
for tgt, names in APP_ALIASES.items():
    ctx = 'categories' if tgt.startswith('cat-') else 'apps'
    for n in names:
        link(ctx, n, tgt)
link('apps', 'view-app-grid', 'saviarde-allapps')
CAT_ALIASES = {
    'cat-accessories': ['applications-accessories', 'applications-utilities', 'utilities'], 'cat-development': ['applications-development', 'applications-engineering'],
    'cat-games': ['applications-games', 'input-gaming'], 'cat-graphics': ['applications-graphics'], 'cat-internet': ['applications-internet'],
    'cat-multimedia': ['applications-multimedia'], 'cat-office': ['applications-office'], 'cat-other': ['applications-other'],
    'cat-science': ['applications-science', 'applications-education'], 'cat-system': ['applications-system'],
    'cat-settings': ['preferences-desktop-categories', 'applications-settings', 'preferences-other'],
    'cat-favorites': ['user-bookmarks-cat', 'emblem-favorite-cat'], 'cat-recent': ['document-open-recent-cat'], 'cat-all': ['applications-all-cat'],
}
for tgt, names in CAT_ALIASES.items():
    for n in names:
        link('categories', n, tgt)

# ---- 2. папки, устройства, типы файлов
for n, em in FOLDERS.items():
    write(f'places/scalable/{n}', folder_svg(em))
for n, kind in DEVICES.items():
    ctx = 'places' if n.startswith(('user-trash', 'trash', 'emptytrash')) else 'devices'
    write(f'{ctx}/scalable/{n}', device_svg(kind))
link('devices', 'saviarde-this-pc-dev', 'computer')
for n, (lab, band, em) in MIMES.items():
    write(f'mimetypes/scalable/{n}', page_svg(lab, band, em))

# ---- 3. символические (+ обычные светлые копии для тёмной темы)
SYM['system-suspend'] = C(8, 8, 5.8).difference(C(11.2, 5.2, 4.8))
SYM['weather-clear-night'] = SYM['system-suspend']
CTX_OF = lambda n: ('status' if n.startswith(('battery', 'network', 'nm-', 'audio-volume', 'bluetooth', 'notification', 'microphone', 'security', 'software-update', 'dialog', 'ac-adapter', 'xfce4-'))
                    else 'places' if n.startswith(('folder', 'user-', 'go-home'))
                    else 'devices' if n.startswith(('computer', 'drive', 'media-removable', 'media-optical', 'phone', 'printer', 'camera', 'input', 'audio-', 'video-display'))
                    else 'categories' if n.startswith('applications-')
                    else 'emblems' if n.startswith('emblem')
                    else 'actions')
for n, g in SYM.items():
    ctx = CTX_OF(n)
    svg = symbolic_svg(g)
    write(f'{ctx}/symbolic/{n}-symbolic', svg)
    # обычный (не symbolic) вариант нужен только там, где нет цветного значка
    plain = f'{OUT}/{ctx}/scalable/{n}.svg'
    exists = any(os.path.lexists(f'{OUT}/{c}/scalable/{n}.svg') for c in DIRS)
    if not exists:
        with open(plain, 'w') as f:
            f.write(svg.replace('#bebebe', '#D9D4CC'))

# ---- 3б. кнопки питания «Пуска» (xfsm-*) — светлые символы, без цвета
XFSM = {'xfsm-lock': 'system-lock-screen', 'xfsm-reboot': 'system-reboot', 'xfsm-shutdown': 'system-shutdown',
        'xfsm-suspend': 'system-suspend', 'xfsm-hibernate': 'system-suspend', 'xfsm-logout': 'system-log-out',
        'xfsm-switch-user': 'system-switch-user', 'system-hibernate': 'system-suspend'}
for n, src in XFSM.items():
    svg = symbolic_svg(SYM[src])
    for p in (f'{OUT}/actions/scalable/{n}.svg', f'{OUT}/apps/scalable/{n}.svg'):
        if os.path.lexists(p): os.remove(p)
    with open(f'{OUT}/actions/scalable/{n}.svg', 'w') as f:
        f.write(svg.replace('#bebebe', '#D9D4CC'))
    with open(f'{OUT}/actions/symbolic/{n}-symbolic.svg', 'w') as f:
        f.write(svg)
for n in ('system-lock-screen', 'system-reboot', 'system-shutdown', 'system-suspend', 'system-log-out', 'system-switch-user'):
    p = f'{OUT}/actions/scalable/{n}.svg'
    if os.path.lexists(p): os.remove(p)
    with open(p, 'w') as f:
        f.write(symbolic_svg(SYM[n]).replace('#bebebe', '#D9D4CC'))
# категории «Избранное» и «Недавние» в «Пуске»
for n, tgt in (('bookmark-new', 'cat-favorites'), ('user-bookmarks', 'cat-favorites'), ('document-open-recent', 'cat-recent')):
    for c in DIRS:
        p = f'{OUT}/{c}/scalable/{n}.svg'
        if os.path.lexists(p): os.remove(p)
    os.symlink(f'../../categories/scalable/{tgt}.svg', f'{OUT}/apps/scalable/{n}.svg')

# ---- 4. index.theme
dirs = []
idx = ['[Icon Theme]', 'Name=Saviarde', 'Comment=SAVIARDE original icon family', 'Inherits=Adwaita,hicolor',
       'Example=folder', 'FollowsColorScheme=true']
sect = []
for d, ctxname in DIRS.items():
    dirs += [f'{d}/scalable', f'{d}/symbolic']
    sect.append(f'\n[{d}/scalable]\nContext={ctxname}\nSize=64\nMinSize=8\nMaxSize=512\nType=Scalable')
    sect.append(f'\n[{d}/symbolic]\nContext={ctxname}\nSize=16\nMinSize=8\nMaxSize=512\nType=Scalable')
idx.append('Directories=' + ','.join(dirs))
with open(f'{OUT}/index.theme', 'w') as f:
    f.write('\n'.join(idx) + '\n' + '\n'.join(sect) + '\n')
cnt = sum(len(fs) for _, _, fs in os.walk(OUT))
print('icons:', cnt)
