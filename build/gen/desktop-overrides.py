#!/usr/bin/python3
# Генерирует /usr/local/share/applications/*.desktop с русскими подписями «как в Windows».
# Файлы с тем же ID перекрывают системные (XDG_DATA_DIRS: /usr/local/share раньше /usr/share).
import sys, os, re
R, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SRC = R + '/usr/share/applications/'
# id: (ru, uk, en, extra-categories or None)
NAMES = {
 'thunar': ('Проводник', 'Провідник', 'File Explorer', None),
 'org.xfce.mousepad': ('Блокнот', 'Блокнот', 'Notepad', None),
 'org.gnome.Calculator': ('Калькулятор', 'Калькулятор', 'Calculator', None),
 'org.xfce.ristretto': ('Фотографии', 'Фотографії', 'Photos', None),
 'com.github.maoschanz.drawing': ('Paint', 'Paint', 'Paint', None),
 'io.github.celluloid_player.Celluloid': ('Медиаплеер', 'Медіаплеєр', 'Media Player', None),
 'xfce4-screenshooter': ('Ножницы', 'Ножиці', 'Snipping Tool', None),
 'simplescreenrecorder': ('Запись экрана', 'Запис екрана', 'Screen Recorder', None),
 'xfce4-taskmanager': ('Диспетчер задач', 'Диспетчер завдань', 'Task Manager', None),
 'xfce-settings-manager': ('Параметры', 'Параметри', 'Settings', None),
 'xfce4-terminal': ('Терминал', 'Термінал', 'Terminal', None),
 'org.gnome.Software': ('Центр приложений', 'Центр застосунків', 'App Center', None),
 'atril': ('Просмотр PDF', 'Перегляд PDF', 'PDF Viewer', None),
 'org.gnome.Cheese': ('Камера', 'Камера', 'Camera', None),
 'timeshift-gtk': ('Восстановление системы', 'Відновлення системи', 'System Restore', 'X-XFCE-SettingsDialog;X-XFCE-SystemSettings;'),
 'org.gnome.DiskUtility': ('Управление дисками', 'Керування дисками', 'Disk Management', 'X-XFCE-SettingsDialog;X-XFCE-HardwareSettings;'),
 'blueman-manager': ('Bluetooth', 'Bluetooth', 'Bluetooth', 'X-XFCE-SettingsDialog;X-XFCE-HardwareSettings;'),
 'update-manager': ('Центр обновлений', 'Центр оновлень', 'Software Update', 'X-XFCE-SettingsDialog;X-XFCE-SystemSettings;'),
 'xarchiver': ('Архиватор', 'Архіватор', 'Archive Manager', None),
 'libreoffice-writer': ('Writer — документы', 'Writer — документи', 'Writer', None),
 'libreoffice-calc': ('Calc — таблицы', 'Calc — таблиці', 'Calc', None),
 'libreoffice-impress': ('Impress — презентации', 'Impress — презентації', 'Impress', None),
 'firefox': ('Firefox', 'Firefox', 'Firefox', None),
 'pavucontrol': ('Звук', 'Звук', 'Sound', 'X-XFCE-SettingsDialog;X-XFCE-HardwareSettings;'),
 'nm-connection-editor': ('Сеть и Интернет', 'Мережа та Інтернет', 'Network & Internet', 'X-XFCE-SettingsDialog;X-XFCE-SystemSettings;'),
 'system-config-printer': ('Принтеры', 'Принтери', 'Printers', 'X-XFCE-SettingsDialog;X-XFCE-HardwareSettings;'),
 'software-properties-gtk': ('Источники обновлений', 'Джерела оновлень', 'Software Sources', None),
 'software-properties-drivers': ('Дополнительные драйверы', 'Додаткові драйвери', 'Additional Drivers', None),
 'xfce4-appfinder': ('Выполнить', 'Виконати', 'Run', None),
 # «Параметры» (разделы)
 'xfce-display-settings': ('Экран', 'Екран', 'Display', None),
 'xfce-keyboard-settings': ('Клавиатура и сочетания клавиш', 'Клавіатура', 'Keyboard', None),
 'xfce-mouse-settings': ('Мышь и сенсорная панель', 'Миша і сенсорна панель', 'Mouse & Touchpad', None),
 'xfce-ui-settings': ('Оформление: тема, значки, шрифты', 'Оформлення', 'Appearance', None),
 'xfce-backdrop-settings': ('Фон рабочего стола и значки', 'Тло стільниці', 'Background', None),
 'xfce4-power-manager-settings': ('Питание и батарея', 'Живлення та батарея', 'Power & Battery', None),
 'xfce-wm-settings': ('Окна', 'Вікна', 'Windows', None),
 'xfce-wmtweaks-settings': ('Окна: дополнительно', 'Вікна: додатково', 'Windows: advanced', None),
 'xfce4-notifyd-config': ('Уведомления', 'Сповіщення', 'Notifications', None),
 'xfce-session-settings': ('Автозагрузка и сеанс', 'Автозапуск і сеанс', 'Startup & Session', None),
 'xfce4-settings-editor': ('Редактор параметров (для опытных)', 'Редактор параметрів', 'Settings Editor', None),
 'xfce4-mime-settings': ('Приложения по умолчанию', 'Типові застосунки', 'Default Apps', None),
 'xfce4-accessibility-settings': ('Специальные возможности', 'Спеціальні можливості', 'Accessibility', None),
 'xfce-workspaces-settings': ('Рабочие столы', 'Робочі столи', 'Virtual Desktops', None),
 'panel-preferences': ('Панель задач', 'Панель завдань', 'Taskbar', None),
 'xfce4-color-settings': ('Цветовые профили', 'Колірні профілі', 'Color Profiles', None),
 'xfce4-clipman-settings': ('Буфер обмена', 'Буфер обміну', 'Clipboard', None),
}
HIDE = ['thunar-bulk-rename','thunar-settings','xfce4-file-manager','xfce4-web-browser','xfce4-mail-reader',
        'xfce4-terminal-emulator','xfce4-run','mpv','libreoffice-startcenter','libreoffice-draw','libreoffice-xsltfilter',
        'gcr-prompter','gcr-viewer','geoclue-demo-agent','python3.12','org.gnome.Shell.Extensions','org.gnome.Shell',
        'kcm_trash','ktelnetservice5','org.kde.kded5','org.kde.kwalletd5','org.gnome.Zenity','software-properties-livepatch',
        'gnome-software-local-file-snap','blueman-adapters','org.gnome.seahorse.Application','xfce4-session-logout',
        'calamares','org.xfce.mousepad-settings','xfce4-terminal-settings','thunar-volman-settings','nm-applet','xfce4-clipman',
        'google-maps-geo-handler','openstreetmap-geo-handler','qwant-maps-geo-handler','wheelmap-geo-handler','panel-desktop-handler']

def load(i):
    p = SRC + i + '.desktop'
    return open(p, encoding='utf-8').read() if os.path.exists(p) else None

def setkey(text, key, val):
    # заменить/добавить ключ только в секции [Desktop Entry]
    head, sep, rest = text.partition('\n[Desktop Action')
    pat = re.compile('^' + re.escape(key) + '=.*$', re.M)
    if pat.search(head): head = pat.sub(lambda m: key + '=' + val, head)
    else: head = head.rstrip('\n') + '\n' + key + '=' + val + '\n'
    return head + (sep + rest if sep else '')

EXEC = {'blueman-manager': "sh -c 'pgrep -f blueman-applet >/dev/null || (blueman-applet &) ; sleep 1; exec blueman-manager'"}
missing = []
for i, (ru, uk, en, cats) in NAMES.items():
    t = load(i)
    if t is None: missing.append(i); continue
    t = re.sub(r'^X-Ubuntu-Gettext-Domain=.*\n', '', t, flags=re.M)
    t = re.sub(r'^X-GNOME-Gettext-Domain=.*\n', '', t, flags=re.M)
    t = setkey(t, 'Name', en); t = setkey(t, 'Name[ru]', ru); t = setkey(t, 'Name[uk]', uk)
    t = setkey(t, 'X-GNOME-FullName[ru]', ru); t = setkey(t, 'X-GNOME-FullName', en)
    if i in EXEC: t = re.sub(r'^Exec=.*$', 'Exec=' + EXEC[i], t, count=1, flags=re.M)
    if cats:
        m = re.search(r'^Categories=(.*)$', t, re.M)
        c = (m.group(1) if m else '')
        if not c.endswith(';') and c: c += ';'
        t = setkey(t, 'Categories', c + cats)
        t = re.sub(r'^OnlyShowIn=.*\n', '', t, flags=re.M)
    open(os.path.join(OUT, i + '.desktop'), 'w', encoding='utf-8').write(t)
for i in HIDE:
    t = load(i)
    if t is None: continue
    t = setkey(t, 'NoDisplay', 'true')
    open(os.path.join(OUT, i + '.desktop'), 'w', encoding='utf-8').write(t)
print('missing:', missing)
