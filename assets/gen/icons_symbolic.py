# SAVIARDE icon system — symbolic (monochrome, recolored by GTK) 16x16 glyphs
from icons_core import *
import math

S = 1.6   # stroke


def chev(dir_):
    pts = [(10, 3.5), (5.5, 8), (10, 12.5)]
    g = L(pts, S + .2)
    return affinity.rotate(g, {'left': 0, 'up': 90, 'right': 180, 'down': 270}[dir_], origin=(8, 8))


def tri(dir_):
    g = P([(10, 4.5), (5, 8), (10, 11.5)]).buffer(.6, join_style='round')
    return affinity.rotate(g, {'left': 0, 'up': 90, 'right': 180, 'down': 270}[dir_], origin=(8, 8))


def arrow(dir_):
    g = U(L([(13, 8), (3.5, 8)], S), L([(7.5, 4), (3.5, 8), (7.5, 12)], S))
    return affinity.rotate(g, {'left': 0, 'up': 90, 'right': 180, 'down': 270}[dir_], origin=(8, 8))


def x_(r=4.2, c=(8, 8)):
    cx, cy = c
    return U(L([(cx - r, cy - r), (cx + r, cy + r)], S), L([(cx + r, cy - r), (cx - r, cy + r)], S))


def plus(r=5):
    return U(L([(8, 8 - r), (8, 8 + r)], S), L([(8 - r, 8), (8 + r, 8)], S))


def minus(r=5):
    return L([(8 - r, 8), (8 + r, 8)], S)


def circ_icon(inner):
    return U(ring(8, 8, 6.2, S), inner)


def mag(extra=None):
    g = U(ring(6.8, 6.8, 4.3, S), L([(10, 10), (13.5, 13.5)], S + .3))
    return U(g, extra) if extra is not None else g


def house():
    return U(L([(2.5, 8), (8, 3), (13.5, 8)], S), L([(4.5, 7), (4.5, 13), (11.5, 13), (11.5, 7)], S))


def bell():
    return U(A(8, 7, 4, 180, 360, S), L([(4, 7), (4, 10.5)], S), L([(12, 7), (12, 10.5)], S), L([(2.8, 11), (13.2, 11)], S), C(8, 13.5, 1.3))


def speaker(level):
    sp = P([(2, 6), (4.5, 6), (8, 3), (8, 13), (4.5, 10), (2, 10)]).buffer(.4)
    if level == 'muted':
        return U(sp, x_(2.2, (12, 8)))
    waves = []
    if level in ('low', 'medium', 'high'):
        waves.append(A(8, 8, 2.6, -50, 50, S))
    if level in ('medium', 'high'):
        waves.append(A(8, 8, 5, -50, 50, S))
    if level == 'high':
        waves.append(A(8, 8, 7.2, -45, 45, S))
    return U(sp, *waves)


def wifi(n):  # n = 0..4 bars lit; unlit drawn thin
    parts = []
    for i, r in enumerate((3.6, 7.2, 10.8)):
        w = S if i < n - 1 else .6
        parts.append(A(8, 13.5, r, 225, 315, w))
    parts.append(C(8, 13, 1.4 if n > 0 else .8))
    return U(*parts)


def battery(level, charging=False):
    b = RRo(1.5, 4.5, 11.5, 7, 1.6, S - .2)
    tip = RR(13.6, 6.6, 1.4, 2.8, .5)
    fill = None
    if level > 0:
        wmax = 8.3
        fill = RR(3.1, 6.1, max(.8, wmax * level / 100), 3.8, .6)
    g = U(b, tip, fill)
    if charging:
        bolt = P([(8.3, 3.2), (5.2, 8.6), (7.6, 8.6), (6.8, 12.8), (10.4, 7.2), (8, 7.2)])
        g = g.difference(bolt.buffer(.9)).union(bolt)
    return g


def power():
    return U(A(8, 8.6, 5.2, -55, 235, S), L([(8, 2), (8, 7.5)], S))


def lock(open_=False):
    body = RRo(3.5, 7.5, 9, 6.5, 1.5, S - .2)
    sh = A(8, 7, 3, 180, 360 if not open_ else 330, S)
    leg = L([(5, 7), (5, 7.6)], S)
    return U(body, sh, leg, C(8, 10.7, .9))


def gear_s():
    out = C(8, 8, 4.4)
    teeth = U(*[affinity.rotate(RR(7, 1.6, 2, 2.6, .5), a, origin=(8, 8)) for a in range(0, 360, 45)])
    return U(out, teeth).difference(C(8, 8, 2))


def star(filled=True):
    pts = []
    for i in range(10):
        r = 6.4 if i % 2 == 0 else 2.7
        a = math.radians(-90 + i * 36)
        pts.append((8 + r * math.cos(a), 8.6 + r * math.sin(a)))
    s = P(pts).buffer(.3, join_style='round')
    return s if filled else s.exterior.buffer(S / 2 - .1, **CAP)


def page(fold=True):
    return U(L([(9, 2.5), (4, 2.5), (4, 13.5), (12, 13.5), (12, 5.5), (9, 2.5), (9, 5.5), (12, 5.5)], S - .2))


def folder_s():
    return U(L([(2, 12.5), (2, 3.5), (6.5, 3.5), (8, 5), (14, 5), (14, 12.5), (2, 12.5)], S - .2))


SYM = {}
for d in ('left', 'right', 'up', 'down'):
    pass
SYM.update({
    'go-previous': chev('left'), 'go-next': chev('right'), 'go-up': chev('up'), 'go-down': chev('down'),
    'go-previous-rtl': chev('right'), 'go-next-rtl': chev('left'),
    'pan-start': tri('left'), 'pan-end': tri('right'), 'pan-up': tri('up'), 'pan-down': tri('down'),
    'pan-start-rtl': tri('right'), 'pan-end-rtl': tri('left'),
    'go-first': U(chev('left'), L([(4, 3.5), (4, 12.5)], S)), 'go-last': U(chev('right'), L([(12, 3.5), (12, 12.5)], S)),
    'go-top': U(chev('up'), L([(3.5, 3.5), (12.5, 3.5)], S)), 'go-bottom': U(chev('down'), L([(3.5, 12.5), (12.5, 12.5)], S)),
    'go-home': house(), 'user-home': house(), 'folder-home': house(),
    'go-jump': arrow('right'), 'arrow-left': arrow('left'), 'arrow-right': arrow('right'), 'arrow-up': arrow('up'), 'arrow-down': arrow('down'),
    'edit-find': mag(), 'system-search': mag(), 'search': mag(), 'find-location': mag(),
    'zoom-in': mag(U(L([(6.8, 4.9), (6.8, 8.7)], 1.3), L([(4.9, 6.8), (8.7, 6.8)], 1.3))),
    'zoom-out': mag(L([(4.9, 6.8), (8.7, 6.8)], 1.3)),
    'zoom-fit-best': U(L([(2.5, 6), (2.5, 2.5), (6, 2.5)], S), L([(10, 2.5), (13.5, 2.5), (13.5, 6)], S), L([(13.5, 10), (13.5, 13.5), (10, 13.5)], S), L([(6, 13.5), (2.5, 13.5), (2.5, 10)], S)),
    'zoom-original': U(RRo(3, 3, 10, 10, 2, S - .2), L([(6.5, 6.5), (6.5, 9.5)], S)),
    'edit-clear': circ_icon(x_(2.6)), 'edit-clear-all': x_(), 'window-close': x_(3.8), 'process-stop': circ_icon(x_(2.6)),
    'window-minimize': L([(4, 11), (12, 11)], S), 'window-maximize': RRo(3.8, 3.8, 8.4, 8.4, 1.8, S - .1),
    'window-restore': U(RRo(3, 5.5, 7.5, 7.5, 1.5, S - .2), L([(5.5, 4.5), (5.5, 3), (13, 3), (13, 10.5), (11.5, 10.5)], S - .2)),
    'list-add': plus(), 'list-remove': minus(), 'value-increase': plus(4.3), 'value-decrease': minus(4.3),
    'open-menu': U(L([(2.5, 4), (13.5, 4)], S), L([(2.5, 8), (13.5, 8)], S), L([(2.5, 12), (13.5, 12)], S)),
    'view-more': U(C(8, 3.5, 1.4), C(8, 8, 1.4), C(8, 12.5, 1.4)),
    'view-more-horizontal': U(C(3.5, 8, 1.4), C(8, 8, 1.4), C(12.5, 8, 1.4)),
    'view-list': U(*[U(C(3, y, 1.1), L([(6, y), (13.5, y)], S)) for y in (4, 8, 12)]),
    'view-grid': U(RR(2.5, 2.5, 4.5, 4.5, 1), RR(9, 2.5, 4.5, 4.5, 1), RR(2.5, 9, 4.5, 4.5, 1), RR(9, 9, 4.5, 4.5, 1)),
    'view-app-grid': U(*[C(3.5 + 4.5 * i, 3.5 + 4.5 * j, 1.35) for i in range(3) for j in range(3)]),
    'view-refresh': U(A(8, 8, 5, -60, 230, S), P([(12.2, 1.6), (13.4, 6.4), (8.8, 5.2)])),
    'view-reveal': U(A(8, 13, 7.5, 222, 318, S), A(8, 3, 7.5, 42, 138, S), C(8, 8, 2)),
    'view-conceal': U(A(8, 13, 7.5, 222, 318, S), A(8, 3, 7.5, 42, 138, S), C(8, 8, 2), L([(3, 13), (13, 3)], S)),
    'view-sort-ascending': U(L([(3, 4), (9, 4)], S), L([(3, 8), (11, 8)], S), L([(3, 12), (13, 12)], S)),
    'view-sort-descending': U(L([(3, 4), (13, 4)], S), L([(3, 8), (11, 8)], S), L([(3, 12), (9, 12)], S)),
    'view-paged': U(RRo(2.5, 3.5, 4.5, 9, 1, S - .3), RRo(9, 3.5, 4.5, 9, 1, S - .3)),
    'sidebar-show': U(RRo(2, 3, 12, 10, 1.6, S - .3), L([(6, 3), (6, 13)], S - .3)),
    'object-select': L([(3, 8.5), (6.5, 12), (13, 4.5)], S + .2), 'emblem-ok': L([(3, 8.5), (6.5, 12), (13, 4.5)], S + .2),
    'checkbox-checked': L([(3, 8.5), (6.5, 12), (13, 4.5)], S + .2),
    'dialog-information': circ_icon(U(C(8, 5, 1.1), L([(8, 7.3), (8, 11.3)], S))), 'help-about': circ_icon(U(C(8, 5, 1.1), L([(8, 7.3), (8, 11.3)], S))),
    'dialog-question': circ_icon(U(A(8, 6.2, 2.1, 180, 400, S), L([(8, 8.3), (8, 9.4)], S), C(8, 11.6, 1))),
    'help-browser': circ_icon(U(A(8, 6.2, 2.1, 180, 400, S), L([(8, 8.3), (8, 9.4)], S), C(8, 11.6, 1))),
    'dialog-warning': U(P([(8, 1.6), (15, 14), (1, 14)]).exterior.buffer(S / 2 - .05, **CAP), L([(8, 6), (8, 9.5)], S), C(8, 11.8, 1)),
    'dialog-error': circ_icon(x_(2.5)), 'dialog-password': lock(), 'action-unavailable': circ_icon(L([(4, 12), (12, 4)], S)),
    'edit-copy': U(RRo(5.5, 5.5, 8, 8.5, 1.5, S - .2), L([(3, 10.5), (2.5, 10.5), (2.5, 2.5), (10, 2.5), (10, 3.5)], S - .2)),
    'edit-cut': U(ring(4.5, 11.5, 2, S - .2), ring(11.5, 11.5, 2, S - .2), L([(6, 10), (12, 2)], S - .2), L([(10, 10), (4, 2)], S - .2)),
    'edit-paste': U(RRo(3, 3.5, 10, 10.5, 1.5, S - .2).difference(box(5.5, 2, 10.5, 5)), RR(5.5, 2, 5, 2.8, 1)),
    'edit-delete': U(L([(4.2, 5.5), (5, 14), (11, 14), (11.8, 5.5)], S - .2), L([(2.5, 4), (13.5, 4)], S - .2), L([(6.3, 3.8), (6.8, 2), (9.2, 2), (9.7, 3.8)], S - .4)),
    'user-trash': U(L([(4.2, 5.5), (5, 14), (11, 14), (11.8, 5.5)], S - .2), L([(2.5, 4), (13.5, 4)], S - .2), L([(6.3, 3.8), (6.8, 2), (9.2, 2), (9.7, 3.8)], S - .4)),
    'edit-undo': U(A(9, 9.5, 4, -90, 90, S), L([(9, 13.5), (5, 13.5)], S), L([(9, 5.5), (3.5, 5.5)], S), L([(6, 3), (3.5, 5.5), (6, 8)], S)),
    'edit-redo': affinity.scale(U(A(9, 9.5, 4, -90, 90, S), L([(9, 13.5), (5, 13.5)], S), L([(9, 5.5), (3.5, 5.5)], S), L([(6, 3), (3.5, 5.5), (6, 8)], S)), -1, 1, origin=(8, 8)),
    'edit-select-all': U(*[L([(x, 2.5), (x + 2, 2.5)], S - .3) for x in (2.5, 7, 11.5)], *[L([(x, 13.5), (x + 2, 13.5)], S - .3) for x in (2.5, 7, 11.5)], L([(2.5, 6), (2.5, 10)], S - .3), L([(13.5, 6), (13.5, 10)], S - .3)),
    'document-new': U(page(), plus(2).buffer(0).intersection(box(0, 0, 16, 16)).__class__([]) if False else page(), L([(8, 8), (8, 12)], S - .2), L([(6, 10), (10, 10)], S - .2)),
    'document-open': U(L([(2, 12.5), (2, 3.5), (6.5, 3.5), (8, 5), (13, 5), (13, 7)], S - .2), L([(2, 12.5), (4.5, 7.5), (15, 7.5), (12.5, 12.5), (2, 12.5)], S - .2)),
    'document-save': U(L([(8, 2), (8, 10)], S), L([(4.8, 7), (8, 10.2), (11.2, 7)], S), L([(2.5, 10.5), (2.5, 13.5), (13.5, 13.5), (13.5, 10.5)], S)),
    'document-save-as': U(L([(8, 2), (8, 10)], S), L([(4.8, 7), (8, 10.2), (11.2, 7)], S), L([(2.5, 10.5), (2.5, 13.5), (13.5, 13.5), (13.5, 10.5)], S), C(13, 3, 1.3)),
    'document-print': U(RRo(2, 6, 12, 5.5, 1.4, S - .2).difference(box(4, 9, 12, 13)), L([(4.5, 6), (4.5, 2.5), (11.5, 2.5), (11.5, 6)], S - .3), RRo(4.5, 9.5, 7, 4.5, .5, S - .3)),
    'document-properties': U(L([(2.5, 5), (13.5, 5)], S - .2), L([(2.5, 11), (13.5, 11)], S - .2), C(6, 5, 2), C(10, 11, 2)),
    'document-edit': U(L([(3, 13), (3.5, 10.5), (11, 3), (13, 5), (5.5, 12.5), (3, 13)], S - .2)),
    'text-editor': U(L([(3, 13), (3.5, 10.5), (11, 3), (13, 5), (5.5, 12.5), (3, 13)], S - .2)),
    'document-open-recent': U(ring(8, 8, 6, S - .2), L([(8, 4.5), (8, 8.3), (10.6, 9.8)], S - .2)),
    'folder': folder_s(), 'folder-new': U(folder_s(), L([(8, 7), (8, 11)], S - .3), L([(6, 9), (10, 9)], S - .3)),
    'folder-open': U(L([(2, 12.5), (2, 3.5), (6.5, 3.5), (8, 5), (13, 5), (13, 7)], S - .2), L([(2, 12.5), (4.5, 7.5), (15, 7.5), (12.5, 12.5), (2, 12.5)], S - .2)),
    'folder-documents': U(folder_s(), L([(5.5, 9), (10.5, 9)], S - .4)), 'folder-download': U(folder_s(), L([(8, 7), (8, 11)], S - .4), L([(6.3, 9.5), (8, 11.2), (9.7, 9.5)], S - .4)),
    'folder-music': U(folder_s(), C(7, 10.3, 1.2), L([(8, 10.3), (8, 7), (10, 7)], S - .5)), 'folder-pictures': U(folder_s(), L([(4.5, 11), (7, 8.5), (9, 10.3), (11.5, 8)], S - .5)),
    'folder-videos': U(folder_s(), P([(6.6, 7.2), (10, 9), (6.6, 10.8)])), 'folder-remote': U(folder_s(), ring(8, 9, 2, S - .6)),
    'user-desktop': U(RRo(2, 2.5, 12, 8.5, 1.5, S - .2), L([(5.5, 13.5), (10.5, 13.5)], S - .2)), 'folder-templates': folder_s(), 'folder-publicshare': folder_s(),
    'computer': U(RRo(2, 2.5, 12, 8.5, 1.5, S - .2), L([(5.5, 13.5), (10.5, 13.5)], S - .2), L([(8, 11), (8, 13.5)], S - .2)),
    'video-display': U(RRo(2, 2.5, 12, 8.5, 1.5, S - .2), L([(5.5, 13.5), (10.5, 13.5)], S - .2)),
    'drive-harddisk': U(RRo(1.8, 4.5, 12.4, 7, 1.8, S - .2), C(11.3, 9, 1), L([(4, 9), (8, 9)], S - .4)),
    'drive-removable-media': U(RRo(4.5, 5.5, 7, 9, 1.6, S - .2), RRo(6, 1.8, 4, 3.7, .5, S - .5)),
    'media-removable': U(RRo(4.5, 5.5, 7, 9, 1.6, S - .2), RRo(6, 1.8, 4, 3.7, .5, S - .5)),
    'drive-optical': U(ring(8, 8, 6, S - .2), ring(8, 8, 1.8, S - .4)), 'media-optical': U(ring(8, 8, 6, S - .2), ring(8, 8, 1.8, S - .4)),
    'media-eject': U(P([(8, 2.5), (13.5, 9), (2.5, 9)]).buffer(.4), L([(2.8, 12.5), (13.2, 12.5)], S)),
    'phone': U(RRo(4.5, 1.8, 7, 12.4, 1.8, S - .2), C(8, 11.6, .9)), 'printer': U(RRo(2, 6, 12, 5.5, 1.4, S - .2).difference(box(4, 9, 12, 13)), L([(4.5, 6), (4.5, 2.5), (11.5, 2.5), (11.5, 6)], S - .3), RRo(4.5, 9.5, 7, 4.5, .5, S - .3)),
    'camera-photo': U(RRo(1.8, 4.5, 12.4, 9, 2, S - .2), ring(8, 9, 2.3, S - .3), L([(5.5, 4.5), (6.5, 2.8), (9.5, 2.8), (10.5, 4.5)], S - .4)),
    'camera-web': U(ring(8, 7, 4.8, S - .2), C(8, 7, 1.5), L([(5, 14), (11, 14)], S - .2)),
    'input-keyboard': U(RRo(1.5, 4, 13, 8, 1.6, S - .3), *[RR(x, 6.2, 1.6, 1.4, .3) for x in (3.6, 6.1, 8.6, 11)], RR(5, 9.2, 6, 1.4, .4)),
    'input-mouse': U(RRo(4.5, 2, 7, 12, 3.5, S - .2), L([(8, 4), (8, 6.5)], S - .3)),
    'input-touchpad': U(RRo(2, 3, 12, 10, 2, S - .2), L([(8, 9.5), (8, 13)], S - .4)),
    'audio-volume-high': speaker('high'), 'audio-volume-medium': speaker('medium'), 'audio-volume-low': speaker('low'),
    'audio-volume-muted': speaker('muted'), 'audio-volume-muted-blocking': speaker('muted'), 'audio-volume-overamplified': speaker('high'),
    'audio-speakers': speaker('high'), 'audio-card': speaker('medium'), 'multimedia-volume-control': speaker('high'),
    'audio-input-microphone': U(RRo(5.8, 1.8, 4.4, 7.4, 2.2, S - .3), A(8, 6.5, 4.6, 20, 160, S - .3), L([(8, 11.2), (8, 14)], S - .3)),
    'microphone-sensitivity-high': U(RRo(5.8, 1.8, 4.4, 7.4, 2.2, S - .3), A(8, 6.5, 4.6, 20, 160, S - .3), L([(8, 11.2), (8, 14)], S - .3)),
    'microphone-sensitivity-muted': U(RRo(5.8, 1.8, 4.4, 7.4, 2.2, S - .3), L([(2.5, 13.5), (13.5, 2.5)], S - .3)),
    'audio-headphones': U(A(8, 9, 5.8, 180, 360, S - .2), RR(1.6, 8.6, 3, 5, 1), RR(11.4, 8.6, 3, 5, 1)),
    'media-playback-start': P([(4.5, 2.5), (13, 8), (4.5, 13.5)]).buffer(.5, join_style='round'),
    'media-playback-pause': U(RR(3.5, 2.5, 3.2, 11, 1), RR(9.3, 2.5, 3.2, 11, 1)),
    'media-playback-stop': RR(3, 3, 10, 10, 1.6), 'media-record': C(8, 8, 5),
    'media-skip-forward': U(P([(2, 3), (8, 8), (2, 13)]), P([(8, 3), (14, 8), (8, 13)])),
    'media-skip-backward': U(P([(14, 3), (8, 8), (14, 13)]), P([(8, 3), (2, 8), (8, 13)])),
    'media-seek-forward': U(P([(2, 3), (8, 8), (2, 13)]), P([(8, 3), (14, 8), (8, 13)])),
    'media-seek-backward': U(P([(14, 3), (8, 8), (14, 13)]), P([(8, 3), (2, 8), (8, 13)])),
    'media-playlist-repeat': U(A(8, 8, 5, 200, 520, S), P([(2.2, 6.2), (5.4, 3), (6, 7)])),
    'media-playlist-shuffle': U(L([(2, 4.5), (5, 4.5), (11, 11.5), (13.5, 11.5)], S - .2), L([(2, 11.5), (5, 11.5), (11, 4.5), (13.5, 4.5)], S - .2)),
    'notification': bell(), 'notifications': bell(), 'preferences-system-notifications': bell(), 'org.xfce.notification': bell(),
    'notification-new': U(bell(), C(12.8, 3.2, 2.3)), 'notification-disabled': U(bell(), L([(2.5, 13.5), (13.5, 2.5)], S)).difference(L([(3.6, 14.6), (14.6, 3.6)], .9)),
    'notifications-disabled': U(bell(), L([(2.5, 13.5), (13.5, 2.5)], S)).difference(L([(3.6, 14.6), (14.6, 3.6)], .9)),
    'system-shutdown': power(), 'system-reboot': U(A(8, 8, 5.5, -40, 250, S), P([(12.7, 2.2), (14.3, 7), (9.6, 5.8)])),
    'system-restart': U(A(8, 8, 5.5, -40, 250, S), P([(12.7, 2.2), (14.3, 7), (9.6, 5.8)])),
    'system-lock-screen': lock(), 'changes-prevent': lock(), 'changes-allow': lock(True), 'channel-secure': lock(),
    'system-log-out': U(L([(9.5, 3), (3, 3), (3, 13), (9.5, 13)], S - .2), L([(6.5, 8), (14, 8)], S - .2), L([(11.5, 5.5), (14, 8), (11.5, 10.5)], S - .2)),
    'system-suspend': A(8, 8, 5.6, 300, 620, S).union(A(10.5, 5.5, 4.5, 100, 260, .01)).difference(C(11, 5, 4.5)).union(A(8, 8, 5.6, -60, 80, .01)),
    'system-switch-user': U(ring(8, 5.5, 2.6, S - .2), A(8, 14, 5.4, 205, 335, S - .2)),
    'avatar-default': U(ring(8, 5.8, 2.6, S - .2), A(8, 14.5, 5.6, 205, 335, S - .2)),
    'preferences-system': gear_s(), 'emblem-system': gear_s(), 'applications-system': gear_s(), 'preferences-other': gear_s(),
    'preferences-desktop': gear_s(), 'org.xfce.settings.manager': gear_s(), 'configure': gear_s(),
    'starred': star(True), 'non-starred': star(False), 'emblem-favorite': star(True), 'bookmark-new': U(L([(4.5, 2.5), (11.5, 2.5), (11.5, 13.5), (8, 10.5), (4.5, 13.5), (4.5, 2.5)], S - .2)),
    'user-bookmarks': U(L([(4.5, 2.5), (11.5, 2.5), (11.5, 13.5), (8, 10.5), (4.5, 13.5), (4.5, 2.5)], S - .2)),
    'mail-send': U(L([(2, 7.5), (14, 2), (9.5, 14), (7.5, 9), (2, 7.5)], S - .2)), 'mail-unread': U(RRo(1.8, 3.5, 12.4, 9, 1.6, S - .3), L([(2.5, 4.5), (8, 9), (13.5, 4.5)], S - .3)),
    'tab-new': U(RRo(2, 2, 12, 12, 2, S - .3), L([(8, 5), (8, 11)], S - .3), L([(5, 8), (11, 8)], S - .3)),
    'window-new': U(RRo(2, 2, 12, 12, 2, S - .3), L([(2, 5.5), (14, 5.5)], S - .3)),
    'image-missing': U(RRo(2, 2, 12, 12, 2, S - .3), L([(5, 5), (11, 11)], S - .3), L([(11, 5), (5, 11)], S - .3)),
    'image-x-generic': U(RRo(2, 3, 12, 10, 1.8, S - .3), L([(4.5, 11), (7, 8), (9, 10), (11.5, 7.5)], S - .4), C(11, 5.8, 1)),
    'text-x-generic': page(), 'x-office-document': page(), 'application-x-executable': gear_s(),
    'network-wired': U(RRo(3, 3.5, 10, 7.5, 1.5, S - .2), L([(8, 11), (8, 14)], S - .2), L([(5, 14), (11, 14)], S - .2), L([(6, 3.5), (6, 5.5)], S - .4), L([(10, 3.5), (10, 5.5)], S - .4)),
    'network-wired-disconnected': U(RRo(3, 3.5, 10, 7.5, 1.5, S - .2), L([(2, 14), (14, 2)], S - .2)),
    'network-offline': U(wifi(0), L([(2, 14), (14, 2)], S - .2)), 'network-error': U(wifi(0), L([(13, 9), (13, 11.5)], S - .2), C(13, 13.6, .9)),
    'network-idle': wifi(4), 'network-transmit-receive': U(L([(5, 13), (5, 3)], S), L([(2.5, 5.5), (5, 3), (7.5, 5.5)], S), L([(11, 3), (11, 13)], S), L([(8.5, 10.5), (11, 13), (13.5, 10.5)], S)),
    'network-transmit': U(L([(8, 13), (8, 3)], S), L([(5, 6), (8, 3), (11, 6)], S)), 'network-receive': U(L([(8, 3), (8, 13)], S), L([(5, 10), (8, 13), (11, 10)], S)),
    'network-vpn': U(P([(8, 1.8), (13.5, 3.8), (13, 9), (8, 14.2), (3, 9), (2.5, 3.8)]).exterior.buffer(S / 2 - .1, **CAP)),
    'network-cellular-connected': U(*[RR(1.5 + 3.4 * i, 12 - 2.6 * i, 2.4, 2 + 2.6 * i, .5) for i in range(4)]),
    'bluetooth-active': L([(4.5, 4.8), (11, 10.5), (8, 13.5), (8, 2.5), (11, 5.5), (4.5, 11.2)], S - .2),
    'bluetooth': L([(4.5, 4.8), (11, 10.5), (8, 13.5), (8, 2.5), (11, 5.5), (4.5, 11.2)], S - .2),
    'bluetooth-disabled': U(L([(4.5, 4.8), (11, 10.5), (8, 13.5), (8, 2.5), (11, 5.5), (4.5, 11.2)], S - .5), L([(2, 14), (14, 2)], S - .2)),
    'blueman': L([(4.5, 4.8), (11, 10.5), (8, 13.5), (8, 2.5), (11, 5.5), (4.5, 11.2)], S - .2),
    'ac-adapter': U(L([(5.5, 2), (5.5, 5)], S), L([(10.5, 2), (10.5, 5)], S), RRo(3.5, 5, 9, 4.5, 1.5, S - .2), L([(8, 9.5), (8, 14)], S)),
    'weather-clear-night': A(8, 8, 5.6, 300, 620, S), 'keyboard-brightness': U(ring(8, 8, 2.5, S - .3), *[affinity.rotate(L([(8, 1.5), (8, 3)], S - .3), a, origin=(8, 8)) for a in range(0, 360, 45)]),
    'display-brightness': U(ring(8, 8, 2.5, S - .3), *[affinity.rotate(L([(8, 1.5), (8, 3)], S - .3), a, origin=(8, 8)) for a in range(0, 360, 45)]),
    'accessories-calculator': U(RRo(3, 2, 10, 12, 2, S - .3), L([(5.5, 5), (10.5, 5)], S - .3), C(5.8, 8.8, .9), C(8, 8.8, .9), C(10.2, 8.8, .9), C(5.8, 11.3, .9), C(8, 11.3, .9), C(10.2, 11.3, .9)),
    'utilities-terminal': U(RRo(1.8, 2.8, 12.4, 10.4, 1.8, S - .3), L([(4.5, 6), (6.8, 8), (4.5, 10)], S - .3), L([(8, 10.5), (11.5, 10.5)], S - .3)),
    'applications-internet': U(ring(8, 8, 6, S - .2), L([(2, 8), (14, 8)], S - .4), affinity.scale(ring(8, 8, 6, S - .2), .45, 1, origin=(8, 8))),
    'web-browser': U(ring(8, 8, 6, S - .2), L([(2, 8), (14, 8)], S - .4), affinity.scale(ring(8, 8, 6, S - .2), .45, 1, origin=(8, 8))),
    'applications-multimedia': U(C(5, 11.5, 1.8), C(11.5, 10.5, 1.8), L([(6.6, 11.5), (6.6, 4), (13.1, 2.8), (13.1, 10.5)], S - .3)),
    'applications-graphics': U(L([(12.5, 3), (7, 8.5)], S + .4), P([(6.4, 8), (8, 9.6), (6, 12.5), (3, 13)]).buffer(.3)),
    'applications-office': page(), 'applications-accessories': U(L([(10.5, 5.5), (3.5, 12.5)], S + .4), ring(11.2, 4.8, 2.4, S).difference(box(11, 1, 15, 4.5))),
    'applications-games': U(RRo(1.8, 5, 12.4, 7, 3.5, S - .2), L([(5, 7.2), (5, 9.8)], S - .4), L([(3.7, 8.5), (6.3, 8.5)], S - .4), C(10.5, 7.5, .9), C(11.8, 9.5, .9)),
    'applications-development': U(L([(5.5, 4.5), (2.5, 8), (5.5, 11.5)], S - .2), L([(10.5, 4.5), (13.5, 8), (10.5, 11.5)], S - .2)),
    'applications-science': U(L([(6.5, 2.5), (6.5, 6.5), (3, 13.5), (13, 13.5), (9.5, 6.5), (9.5, 2.5)], S - .2)),
    'applications-utilities': U(L([(10.5, 5.5), (3.5, 12.5)], S + .4), ring(11.2, 4.8, 2.4, S).difference(box(11, 1, 15, 4.5))),
    'applications-other': U(C(3.5, 8, 1.4), C(8, 8, 1.4), C(12.5, 8, 1.4)),
    'preferences-desktop-display': U(RRo(2, 2.5, 12, 8.5, 1.5, S - .2), L([(5.5, 13.5), (10.5, 13.5)], S - .2)),
    'preferences-desktop-keyboard': U(RRo(1.5, 4, 13, 8, 1.6, S - .3), *[RR(x, 6.2, 1.6, 1.4, .3) for x in (3.6, 6.1, 8.6, 11)], RR(5, 9.2, 6, 1.4, .4)),
    'preferences-desktop-wallpaper': U(RRo(2, 3, 12, 10, 1.8, S - .3), L([(4.5, 11), (7, 8), (9, 10), (11.5, 7.5)], S - .4)),
    'preferences-desktop-locale': U(ring(8, 8, 6, S - .2), L([(2, 8), (14, 8)], S - .4)),
    'preferences-system-time': U(ring(8, 8, 6, S - .2), L([(8, 4.5), (8, 8.3), (10.6, 9.8)], S - .2)),
    'appointment-soon': U(ring(8, 8, 6, S - .2), L([(8, 4.5), (8, 8.3), (10.6, 9.8)], S - .2)),
    'x-office-calendar': U(RRo(2.2, 3.5, 11.6, 10.5, 1.8, S - .3), L([(2.2, 7), (13.8, 7)], S - .3), L([(5.5, 2), (5.5, 4.5)], S - .3), L([(10.5, 2), (10.5, 4.5)], S - .3)),
    'security-high': U(P([(8, 1.8), (13.5, 3.8), (13, 9), (8, 14.2), (3, 9), (2.5, 3.8)]).exterior.buffer(S / 2 - .1, **CAP), L([(5.5, 8), (7.3, 9.8), (10.5, 6.2)], S - .3)),
    'security-medium': U(P([(8, 1.8), (13.5, 3.8), (13, 9), (8, 14.2), (3, 9), (2.5, 3.8)]).exterior.buffer(S / 2 - .1, **CAP)),
    'security-low': U(P([(8, 1.8), (13.5, 3.8), (13, 9), (8, 14.2), (3, 9), (2.5, 3.8)]).exterior.buffer(S / 2 - .1, **CAP), L([(8, 5.5), (8, 8.5)], S - .3), C(8, 10.8, .8)),
    'software-update-available': U(ring(8, 8, 6, S - .2), L([(8, 11), (8, 5)], S - .2), L([(5.5, 7.3), (8, 4.8), (10.5, 7.3)], S - .2)),
    'software-update-urgent': U(ring(8, 8, 6, S - .2), L([(8, 4.5), (8, 8.5)], S - .2), C(8, 11, .9)),
    'emblem-important': U(ring(8, 8, 6, S - .2), L([(8, 4.5), (8, 8.5)], S - .2), C(8, 11, .9)),
    'emblem-shared': U(ring(4, 8, 1.8, S - .4), ring(12, 4, 1.8, S - .4), ring(12, 12, 1.8, S - .4), L([(5.6, 7.2), (10.4, 4.8)], S - .4), L([(5.6, 8.8), (10.4, 11.2)], S - .4)),
    'send-to': U(ring(4, 8, 1.8, S - .4), ring(12, 4, 1.8, S - .4), ring(12, 12, 1.8, S - .4), L([(5.6, 7.2), (10.4, 4.8)], S - .4), L([(5.6, 8.8), (10.4, 11.2)], S - .4)),
    'emblem-symbolic-link': U(L([(5, 11), (11, 5)], S), L([(6.5, 5), (11, 5), (11, 9.5)], S)),
    'emblem-readonly': lock(), 'emblem-unreadable': U(lock(), L([(2, 14), (14, 2)], S - .5)),
    'emblem-default': L([(3, 8.5), (6.5, 12), (13, 4.5)], S + .2), 'process-working': A(8, 8, 5.6, 0, 270, S),
    'content-loading': U(C(3.5, 8, 1.4), C(8, 8, 1.4), C(12.5, 8, 1.4)), 'format-justify-left': U(L([(2.5, 4), (13.5, 4)], S - .2), L([(2.5, 8), (10, 8)], S - .2), L([(2.5, 12), (12, 12)], S - .2)),
    'format-text-bold': U(L([(4.5, 2.8), (4.5, 13.2)], S + .3), A(8, 5.4, 2.6, -90, 90, S + .3), A(8.5, 10.6, 2.8, -90, 90, S + .3), L([(4.5, 2.8), (8, 2.8)], S + .3), L([(4.5, 8), (8.5, 8)], S + .3), L([(4.5, 13.4), (8.5, 13.4)], S + .3)),
    'format-text-italic': U(L([(9.5, 2.8), (6.5, 13.2)], S), L([(7.5, 2.8), (12, 2.8)], S), L([(4, 13.2), (8.5, 13.2)], S)),
    'format-text-underline': U(L([(4.5, 2.5), (4.5, 8), ], S), A(8, 8, 3.5, 0, 180, S), L([(11.5, 2.5), (11.5, 8)], S), L([(3.5, 13.5), (12.5, 13.5)], S)),
    'insert-image': U(RRo(2, 3, 12, 10, 1.8, S - .3), L([(4.5, 11), (7, 8), (9, 10), (11.5, 7.5)], S - .4)),
    'insert-link': U(RRo(1.5, 5.8, 7.5, 4.4, 2.2, S - .2), RRo(7, 5.8, 7.5, 4.4, 2.2, S - .2)),
    'mark-location': U(A(8, 6.5, 4.2, 140, 400, S - .2), L([(4.8, 9.2), (8, 14), (11.2, 9.2)], S - .2), C(8, 6.5, 1.3)),
    'call-start': U(L([(3.2, 3.2), (5.5, 2.5), (7, 5.8), (5.8, 7), (9, 10.2), (10.2, 9), (13.5, 10.5), (12.8, 12.8), (3.2, 3.2)], S - .3)),
    'list-drag-handle': U(*[C(6 + 4 * i, 4 + 4 * j, 1.1) for i in range(2) for j in range(3)]),
    'pane-hide': U(RRo(2, 3, 12, 10, 1.6, S - .3), L([(6, 3), (6, 13)], S - .3)), 'pane-show': U(RRo(2, 3, 12, 10, 1.6, S - .3), L([(10, 3), (10, 13)], S - .3)),
    'xfce-wm-close': x_(3.8), 'xfce-wm-maximize': RRo(3.8, 3.8, 8.4, 8.4, 1.8, S - .1), 'xfce-wm-minimize': L([(4, 11), (12, 11)], S),
})

# Wi-Fi strength & battery series
for nm, n in (('excellent', 4), ('good', 3), ('ok', 2), ('weak', 1), ('none', 0)):
    SYM[f'network-wireless-signal-{nm}'] = wifi(n)
    SYM[f'network-wireless-signal-{nm}-secure'] = wifi(n)
SYM['network-wireless-connected'] = wifi(4); SYM['network-wireless'] = wifi(4)
SYM['network-wireless-offline'] = U(wifi(0), L([(2, 14), (14, 2)], S - .2)); SYM['network-wireless-disconnected'] = SYM['network-wireless-offline']
SYM['network-wireless-acquiring'] = wifi(2); SYM['network-wireless-no-route'] = wifi(0); SYM['network-wireless-hotspot'] = wifi(4)
for pct, n in ((0, 0), (25, 1), (50, 2), (75, 3), (100, 4)):
    for suffix in ('', '-secure'):
        SYM[f'nm-signal-{pct:02d}{suffix}' if pct < 100 else f'nm-signal-100{suffix}'] = wifi(n)
SYM['nm-signal-0'] = wifi(0)
SYM['nm-device-wired'] = SYM['network-wired']; SYM['nm-no-connection'] = SYM['network-offline']
SYM['nm-device-wireless'] = wifi(4); SYM['nm-vpn-active-lock'] = SYM['network-vpn']
for i in range(0, 101, 10):
    SYM[f'battery-level-{i}'] = battery(i)
    SYM[f'battery-level-{i}-charging'] = battery(i, True)
SYM['battery-level-100-charged'] = battery(100, True)
for nm, lv in (('full', 100), ('good', 70), ('low', 25), ('caution', 10), ('empty', 0)):
    SYM[f'battery-{nm}'] = battery(lv)
    SYM[f'battery-{nm}-charging'] = battery(lv, True)
SYM['battery-full-charged'] = battery(100, True); SYM['battery-missing'] = U(battery(0), L([(5, 8), (10, 8)], S - .4))
SYM['battery'] = battery(70); SYM['xfce4-battery-plugin'] = battery(70); SYM['xfce4-power-manager-settings'] = battery(70)
