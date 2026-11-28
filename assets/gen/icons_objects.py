# SAVIARDE icon system — folders, devices, file types (object icons, 100x100)
from icons_core import *
from icons_apps import *
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib.instancer import instantiateVariableFont

_font = None


def text_path(txt, cx, baseline, size):
    """Label as vector path (Space Grotesk Bold, OFL) — no fonts needed at render time."""
    global _font
    if _font is None:
        f = TTFont('/srv/saviarde/dl/fonts/SpaceGrotesk.ttf')
        _font = instantiateVariableFont(f, {'wght': 700})
    gs = _font.getGlyphSet(); cmap = _font.getBestCmap(); upm = _font['head'].unitsPerEm
    k = size / upm
    widths = [gs[cmap[ord(ch)]].width for ch in txt]
    track = 0.04 * upm
    total = sum(widths) + track * (len(txt) - 1)
    x = cx / k - total / 2
    d = ''
    for ch, wdt in zip(txt, widths):
        pen = SVGPathPen(gs)
        gs[cmap[ord(ch)]].draw(TransformPen(pen, (k, 0, 0, -k, x * k, baseline)))
        d += pen.getCommands()
        x += wdt + track
    return d


def emblem(fn, cx, cy, size):
    g = fn()
    minx, miny, maxx, maxy = g.bounds
    s = size / max(maxx - minx, maxy - miny)
    g = affinity.translate(g, -(minx + maxx) / 2, -(miny + maxy) / 2)
    g = affinity.scale(g, s, s, origin=(0, 0))
    return affinity.translate(g, cx, cy)


# ------------------------------------------------------------ folders
def folder_svg(em=None, tint=('#E9B771', '#C68B45', '#A86F2E')):
    top, bot, back = tint
    e = ''
    if em is not None:
        d = path_d(emblem(em, 50, 61, 24))
        e = f'<path d="{d}" fill="#7A4E1C" fill-opacity=".55" fill-rule="evenodd"/><path d="{d}" fill="#FFF3DF" fill-opacity=".35" fill-rule="evenodd" transform="translate(0 .9)"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>
<path d="M14 26 a6 6 0 0 1 6 -6 h20 l7 7 h33 a6 6 0 0 1 6 6 v4 h-72 z" fill="{back}"/>
<rect x="10" y="33.5" width="80" height="53" rx="8" fill="#000" opacity=".25"/>
<rect x="10" y="32" width="80" height="53" rx="8" fill="url(#f)"/>
<rect x="10" y="32" width="80" height="2" rx="1" fill="#fff" opacity=".35"/>
<rect x="10.6" y="32.6" width="78.8" height="51.8" rx="7.4" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="1.2"/>
{e}</svg>'''


def g_house():
    return U(L([(30, 50), (50, 32), (70, 50)], W), L([(36, 46), (36, 68), (64, 68), (64, 46)], W), RR(46, 54, 8, 14, 1))


def g_down():
    return U(L([(50, 30), (50, 62)], W), L([(38, 51), (50, 63), (62, 51)], W), L([(32, 72), (68, 72)], W))


def g_people():
    return U(ring(42, 42, 7, 5.5), A(42, 70, 14, 200, 340, 5.5), ring(62, 44, 6, 5), A(62, 70, 11, 220, 330, 5))


def g_tpl():
    return U(RRo(32, 32, 36, 36, 4, 5.5), L([(32, 46), (68, 46)], 5.5, True), L([(46, 46), (46, 68)], 5.5, True))


def g_globe():
    return U(ring(50, 50, 20, 5.5), L([(30, 50), (70, 50)], 4.5), A(50, 50, 20, -90, 90, 0.01),
             affinity.scale(ring(50, 50, 20, 5.5 * 2), 0.45, 1, origin=(50, 50)).intersection(C(50, 50, 22)))


FOLDERS = {
    'folder': None, 'folder-open': None, 'inode-directory': None, 'folder-visiting': None, 'folder-drag-accept': None,
    'user-home': g_house, 'folder-home': g_house,
    'user-desktop': g_monitor_sm, 'folder-desktop': g_monitor_sm,
    'folder-documents': g_doc, 'folder-download': g_down, 'folder-downloads': g_down,
    'folder-music': g_note, 'folder-pictures': g_photos, 'folder-images': g_photos,
    'folder-videos': g_play, 'folder-video': g_play, 'folder-templates': g_tpl,
    'folder-publicshare': g_people, 'folder-public': g_people,
    'folder-remote': g_globe, 'network-workgroup': g_globe, 'folder-network': g_globe,
    'folder-saved-search': g_search, 'folder-recent': g_restore, 'folder-favorites': g_star,
}


# ------------------------------------------------------------ devices
def device_svg(kind):
    defs = '''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#55534F"/><stop offset="1" stop-color="#2A2928"/></linearGradient>
<linearGradient id="s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A3936"/><stop offset="1" stop-color="#1C1C1B"/></linearGradient></defs>'''
    rim = 'fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="1.2"'
    if kind == 'drive':
        body = f'''<rect x="12" y="32.5" width="76" height="40" rx="9" fill="#000" opacity=".3"/>
<rect x="12" y="30" width="76" height="40" rx="9" fill="url(#g)"/><rect x="12.6" y="30.6" width="74.8" height="38.8" rx="8.4" {rim}/>
<rect x="12" y="30" width="76" height="3" rx="1.5" fill="#fff" opacity=".18"/>
<rect x="22" y="52" width="40" height="4" rx="2" fill="#191918"/><rect x="66" y="52" width="4" height="4" rx="2" fill="#191918"/>
<circle cx="78" cy="54" r="3" fill="{AMBER}"/>'''
    elif kind == 'usb':
        body = f'''<rect x="38" y="13" width="24" height="18" rx="3" fill="#BFB8AC"/><rect x="43" y="18" width="5" height="5" fill="#6E6A63"/><rect x="52" y="18" width="5" height="5" fill="#6E6A63"/>
<rect x="31" y="31.5" width="38" height="57" rx="9" fill="#000" opacity=".3"/>
<rect x="31" y="29" width="38" height="57" rx="9" fill="url(#g)"/><rect x="31.6" y="29.6" width="36.8" height="55.8" rx="8.4" {rim}/>
<rect x="40" y="70" width="20" height="4" rx="2" fill="{AMBER}"/>'''
    elif kind == 'optical':
        body = f'''<circle cx="50" cy="52" r="38" fill="#000" opacity=".3"/>
<defs><radialGradient id="d" cx=".5" cy=".5" r=".5"><stop offset=".25" stop-color="#8E8A84"/><stop offset=".7" stop-color="#D9D3C9"/><stop offset="1" stop-color="#A9A39A"/></radialGradient></defs>
<circle cx="50" cy="50" r="38" fill="url(#d)"/><path d="M50 12 A38 38 0 0 1 88 50 L62 50 A12 12 0 0 0 50 38 Z" fill="{AMBER}" opacity=".35"/>
<circle cx="50" cy="50" r="12" fill="#3A3936"/><circle cx="50" cy="50" r="5" fill="#1d1d1c"/>
<circle cx="50" cy="50" r="37.4" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="1.2"/>'''
    elif kind == 'sd':
        body = f'''<path d="M30 16 h30 l12 12 v58 a6 6 0 0 1 -6 6 h-36 a6 6 0 0 1 -6 -6 v-64 a6 6 0 0 1 6 -6z" fill="url(#g)"/>
<rect x="36" y="20" width="4" height="12" rx="1" fill="{AMBER}"/><rect x="44" y="20" width="4" height="12" rx="1" fill="{AMBER}"/><rect x="52" y="20" width="4" height="12" rx="1" fill="{AMBER}"/>'''
    elif kind == 'computer':
        body = f'''<rect x="10" y="17.5" width="80" height="54" rx="8" fill="#000" opacity=".3"/>
<rect x="10" y="15" width="80" height="54" rx="8" fill="url(#g)"/><rect x="10.6" y="15.6" width="78.8" height="52.8" rx="7.4" {rim}/>
<rect x="15" y="20" width="70" height="44" rx="4" fill="url(#s)"/>
<path d="M15 52 C30 44 42 47 52 52 S74 58 85 50 L85 60 a4 4 0 0 1 -4 4 h-62 a4 4 0 0 1 -4 -4z" fill="#2E2C29"/>
<path d="M15 52 C30 44 42 47 52 52 S74 58 85 50" fill="none" stroke="{AMBER}" stroke-width="1.6" opacity=".9"/>
<path d="M43 69 h14 l3 11 h-20z" fill="#3B3A37"/><rect x="32" y="79" width="36" height="5" rx="2.5" fill="#55534F"/>'''
    elif kind == 'phone':
        body = f'''<rect x="29" y="11.5" width="42" height="78" rx="9" fill="#000" opacity=".3"/>
<rect x="29" y="9" width="42" height="78" rx="9" fill="url(#g)"/><rect x="33" y="17" width="34" height="60" rx="4" fill="url(#s)"/>
<rect x="44" y="80" width="12" height="3" rx="1.5" fill="#8E8A84"/>'''
    elif kind == 'trash' or kind == 'trash-full':
        paper = '' if kind == 'trash' else f'<path d="M37 30 l8 -12 l8 9 l9 -10 l4 13z" fill="#EFE9DE"/><path d="M45 18 l8 9" stroke="#C9C1B4" stroke-width="1.2"/>'
        body = f'''{paper}<path d="M26 36 h48 l-5 50 a6 6 0 0 1 -6 5.5 h-26 a6 6 0 0 1 -6 -5.5z" fill="url(#g)"/>
<rect x="21" y="28" width="58" height="9" rx="4.5" fill="#5C5A56"/><rect x="41" y="22" width="18" height="8" rx="3" fill="#5C5A56"/>
<path d="M41 47 l1.5 32 M59 47 l-1.5 32 M50 47 v32" stroke="#1E1E1D" stroke-width="3.2" stroke-linecap="round"/>
<rect x="21" y="28" width="58" height="2" rx="1" fill="#fff" opacity=".2"/>'''
    elif kind == 'camera':
        body = f'''<rect x="14" y="31" width="72" height="50" rx="10" fill="url(#g)"/><path d="M36 31 l5 -8 h18 l5 8z" fill="#3E3D3A"/>
<circle cx="50" cy="56" r="16" fill="#1d1d1c"/><circle cx="50" cy="56" r="11" fill="#2F3B48"/><circle cx="46" cy="52" r="3" fill="#fff" opacity=".35"/><circle cx="74" cy="41" r="3" fill="{AMBER}"/>'''
    elif kind == 'printer':
        body = f'''<rect x="28" y="16" width="44" height="22" rx="3" fill="#EFE9DE"/><rect x="12" y="36" width="76" height="34" rx="9" fill="url(#g)"/>
<rect x="28" y="60" width="44" height="26" rx="3" fill="#F6F2EA"/><rect x="34" y="68" width="32" height="3" rx="1.5" fill="#C9C1B4"/><rect x="34" y="75" width="22" height="3" rx="1.5" fill="#C9C1B4"/><circle cx="78" cy="46" r="3" fill="{AMBER}"/>'''
    else:
        raise ValueError(kind)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">{defs}{body}</svg>'


DEVICES = {
    'drive-harddisk': 'drive', 'drive-harddisk-system': 'drive', 'drive-harddisk-solidstate': 'drive', 'drive-harddisk-root': 'drive',
    'drive-multidisk': 'drive', 'gnome-dev-harddisk': 'drive', 'drive-harddisk-usb': 'usb', 'drive-harddisk-ieee1394': 'drive',
    'drive-removable-media': 'usb', 'drive-removable-media-usb': 'usb', 'media-removable': 'usb', 'drive-removable-media-usb-pendrive': 'usb',
    'media-flash': 'sd', 'media-flash-sd-mmc': 'sd', 'media-flash-memory-stick': 'sd',
    'media-optical': 'optical', 'drive-optical': 'optical', 'media-optical-cd': 'optical', 'media-optical-dvd': 'optical',
    'media-optical-cd-audio': 'optical', 'media-optical-bd': 'optical', 'media-optical-recordable': 'optical', 'application-x-cd-image': 'optical',
    'media-floppy': 'sd', 'drive-removable-media-floppy': 'sd',
    'computer': 'computer', 'computer-laptop': 'computer', 'video-display': 'computer', 'user-desktop-computer': 'computer',
    'phone': 'phone', 'multimedia-player': 'phone', 'phone-apple-iphone': 'phone', 'pda': 'phone',
    'user-trash': 'trash', 'user-trash-full': 'trash-full', 'trashcan_empty': 'trash', 'trashcan_full': 'trash-full', 'emptytrash': 'trash',
    'camera-photo': 'camera', 'camera-web': 'camera', 'camera': 'camera',
    'printer': 'printer', 'printer-network': 'printer',
}


# ------------------------------------------------------------ file types
def page_svg(label=None, band=None, em=None):
    em_s = ''
    if em is not None:
        em_s = f'<path d="{path_d(emblem(em, 50, 52 if label else 56, 30))}" fill="{band or "#6E6A63"}" fill-rule="evenodd"/>'
    lab = ''
    if label:
        lab = f'<rect x="20" y="66" width="60" height="18" rx="4" fill="{band}"/><path d="{text_path(label, 50, 80.2, 13.5)}" fill="#FBF7F0"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
<defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FAF7F1"/><stop offset="1" stop-color="#E4DDD0"/></linearGradient></defs>
<path d="M24 10.5 h36 l20 20 v58 a6 6 0 0 1 -6 6 h-50 a6 6 0 0 1 -6 -6 v-72 a6 6 0 0 1 6 -6z" fill="#000" opacity=".3" transform="translate(0 1.6)"/>
<path d="M24 10 h36 l20 20 v58 a6 6 0 0 1 -6 6 h-50 a6 6 0 0 1 -6 -6 v-72 a6 6 0 0 1 6 -6z" fill="url(#p)"/>
<path d="M60 10 v14 a6 6 0 0 0 6 6 h14z" fill="#D2C9BA"/>
{em_s}{lab}</svg>'''


def g_lines():
    return U(*[L([(34, y), (66 if i % 3 != 2 else 54, y)], 5) for i, y in enumerate((36, 46, 56, 66))])


def g_gear_s():
    return g_gear()


def g_aa():
    return U(L([(28, 70), (40, 32), (52, 70)], 6), L([(33, 56), (47, 56)], 5), ring(63, 60, 8, 5.5), L([(71, 52), (71, 70)], 5.5))


def g_box():
    return g_archive()


MIMES = {
    'text-x-generic': (None, None, g_lines), 'text-plain': (None, None, g_lines), 'text-x-readme': (None, None, g_lines),
    'application-pdf': ('PDF', '#B4523C', None), 'application-x-pdf': ('PDF', '#B4523C', None),
    'x-office-document': ('DOC', '#4C6E92', None), 'application-msword': ('DOC', '#4C6E92', None),
    'application-vnd.openxmlformats-officedocument.wordprocessingml.document': ('DOCX', '#4C6E92', None),
    'application-vnd.oasis.opendocument.text': ('ODT', '#4C6E92', None),
    'x-office-spreadsheet': ('XLS', '#5E8158', None), 'application-vnd.ms-excel': ('XLS', '#5E8158', None),
    'application-vnd.openxmlformats-officedocument.spreadsheetml.sheet': ('XLSX', '#5E8158', None),
    'application-vnd.oasis.opendocument.spreadsheet': ('ODS', '#5E8158', None), 'text-csv': ('CSV', '#5E8158', None),
    'x-office-presentation': ('PPT', '#B4603F', None), 'application-vnd.ms-powerpoint': ('PPT', '#B4603F', None),
    'application-vnd.openxmlformats-officedocument.presentationml.presentation': ('PPTX', '#B4603F', None),
    'application-vnd.oasis.opendocument.presentation': ('ODP', '#B4603F', None),
    'image-x-generic': (None, '#3F807B', g_photos), 'image-png': ('PNG', '#3F807B', None), 'image-jpeg': ('JPG', '#3F807B', None),
    'image-svg+xml': ('SVG', '#3F807B', None), 'image-gif': ('GIF', '#3F807B', None),
    'audio-x-generic': (None, '#6A4E80', g_note), 'audio-mpeg': ('MP3', '#6A4E80', None), 'audio-x-wav': ('WAV', '#6A4E80', None),
    'video-x-generic': (None, '#2B3646', g_play), 'video-mp4': ('MP4', '#2B3646', None), 'video-x-matroska': ('MKV', '#2B3646', None),
    'package-x-generic': (None, '#9C8458', g_box), 'application-x-archive': ('ZIP', '#9C8458', None), 'application-zip': ('ZIP', '#9C8458', None),
    'application-x-compressed-tar': ('TAR', '#9C8458', None), 'application-x-7z-compressed': ('7Z', '#9C8458', None),
    'application-x-rar': ('RAR', '#9C8458', None), 'application-gzip': ('GZ', '#9C8458', None),
    'application-x-deb': ('DEB', '#B97E3B', None), 'application-vnd.debian.binary-package': ('DEB', '#B97E3B', None),
    'application-x-executable': (None, '#4D4C4A', g_gear_s), 'application-x-sharedlib': (None, '#4D4C4A', g_gear_s),
    'application-x-shellscript': ('SH', '#2A2928', None), 'text-x-script': ('SH', '#2A2928', None),
    'text-x-python': ('PY', '#2A2928', None), 'text-x-source': (None, '#202935', g_code), 'text-x-csrc': ('C', '#202935', None),
    'text-html': (None, '#3F5E7E', g_browser), 'application-json': ('JSON', '#202935', None), 'application-xml': ('XML', '#202935', None),
    'font-x-generic': (None, '#4D4C4A', g_aa), 'application-x-font-ttf': ('TTF', '#4D4C4A', None),
    'application-x-iso9660-image': ('ISO', '#4D4C4A', None), 'application-x-raw-disk-image': ('IMG', '#4D4C4A', None),
    'application-x-desktop': (None, '#B97E3B', g_star), 'application-x-ms-dos-executable': ('EXE', '#6E6A63', None),
    'application-x-msdownload': ('EXE', '#6E6A63', None), 'application-x-appimage': ('APP', '#B97E3B', None),
    'application-vnd.flatpak.ref': ('APP', '#3F5E7E', None), 'application-x-bittorrent': ('TOR', '#3F807B', None),
    'unknown': (None, '#8E8A84', g_dots), 'application-octet-stream': (None, '#8E8A84', g_dots), 'empty': (None, None, None),
    'x-office-drawing': ('ODG', '#B4603F', None), 'text-x-log': ('LOG', '#6E6A63', None), 'application-epub+zip': ('EPUB', '#4C6E92', None),
}
