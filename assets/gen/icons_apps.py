# SAVIARDE icon system — application & category glyphs (100x100, tile area 7..93)
from icons_core import *

W = 7.0     # main stroke
G = 3.6     # stencil gap


def g_folder():
    body = RRo(26, 38, 48, 32, 6, W)
    tab = L([(26, 38), (26, 32), (40, 32), (45, 38)], W)
    return gap(U(body, tab), [(60, 38, G, 10), (26, 56, 10, G)])


def g_computer():
    scr = RRo(25, 29, 50, 34, 5, W)
    stand = U(L([(50, 66), (50, 72)], W), L([(38, 74), (62, 74)], W))
    return gap(U(scr, stand), [(62, 29, G, 10)])


def g_gear():
    out = C(50, 50, 21)
    teeth = U(*[affinity.rotate(RR(46, 23, 8, 10, 2), a, origin=(50, 50)) for a in range(0, 360, 45)])
    g = U(out, teeth).difference(C(50, 50, 13.5))
    return U(g, C(50, 50, 6)).difference(box(48.2, 22, 51.8, 37)).difference(affinity.rotate(box(48.2, 22, 51.8, 37), 180, origin=(50, 50)))


def g_apps():   # Центр приложений: три плитки и «+»
    t = U(RRo(27, 27, 18, 18, 4.5, W - 1.5), RRo(55, 27, 18, 18, 4.5, W - 1.5), RRo(27, 55, 18, 18, 4.5, W - 1.5))
    plus = U(L([(64, 54), (64, 74)], W - 1), L([(54, 64), (74, 64)], W - 1))
    return U(t, plus)


def g_browser():   # компас-глобус: круг с «трафаретной» стрелкой
    r = gap(ring(50, 50, 22, W), [(50, 28, G, 9), (50, 72, G, 9)])
    needle = P([(50, 34), (57, 50), (50, 66), (43, 50)]).difference(box(40, 48.5, 60, 51.5))
    return U(r, needle)


def g_doc():
    page = RRo(31, 25, 38, 50, 5, W - 1)
    lines = U(L([(41, 40), (59, 40)], 5), L([(41, 50), (59, 50)], 5), L([(41, 60), (52, 60)], 5))
    return gap(U(page, lines), [(69, 34, 10, G)])


def g_sheet():
    fr = RRo(27, 29, 46, 42, 5, W - 1)
    grid = U(L([(27, 43), (73, 43)], 4.5, True), L([(27, 57), (73, 57)], 4.5, True), L([(43, 29), (43, 71)], 4.5, True))
    return U(fr, grid)


def g_slides():
    fr = RRo(25, 28, 50, 34, 4, W - 1)
    leg = U(L([(50, 62), (50, 74)], W - 1), L([(41, 75), (59, 75)], W - 1))
    bars = U(L([(39, 54), (39, 48)], 5), L([(50, 54), (50, 40)], 5), L([(61, 54), (61, 45)], 5))
    return U(fr, leg, bars)


def g_notepad():
    pad = RRo(30, 27, 40, 48, 6, W - 1)
    rings = U(L([(40, 22), (40, 31)], 5), L([(50, 22), (50, 31)], 5), L([(60, 22), (60, 31)], 5))
    lines = U(L([(39, 46), (61, 46)], 4.5), L([(39, 57), (55, 57)], 4.5))
    return U(pad.difference(box(35, 24, 65, 30)), rings, lines)


def g_calc():
    keys = U(RR(28, 28, 19, 19, 5), RR(53, 28, 19, 19, 5), RR(28, 53, 19, 19, 5), RR(53, 53, 19, 19, 5))
    sym = U(L([(33, 37.5), (42, 37.5)], 3.2), L([(37.5, 33), (37.5, 42)], 3.2), L([(58, 37.5), (67, 37.5)], 3.2),
            L([(33.5, 58.5), (41.5, 66.5)], 3.2), L([(41.5, 58.5), (33.5, 66.5)], 3.2),
            L([(58, 60), (67, 60)], 3.2), L([(58, 65), (67, 65)], 3.2))
    return keys.difference(sym)


def g_photos():
    fr = RRo(26, 30, 48, 40, 6, W - 1)
    sun = C(60, 43, 4.5)
    mtn = L([(30, 64), (42, 50), (50, 58), (56, 53), (70, 64)], 5.5)
    return U(fr, sun, mtn)


def g_paint():
    brush = U(L([(66, 30), (46, 52)], 8), RR(0, 0, 0.01, 0.01, 0))
    tip = P([(42, 50), (50, 58), (43, 66), (32, 70), (35, 58)])
    return gap(U(brush, tip), [(54, 44, 9, G, 45)])


def g_play():
    r = gap(ring(50, 50, 22, W), [(50, 28, G, 9)])
    tri = P([(44, 39), (61, 50), (44, 61)]).buffer(1.5, join_style='round')
    return U(r, tri)


def g_crop():   # Ножницы: уголки кадра
    a = L([(36, 26), (36, 64), (74, 64)], W)
    b = L([(26, 36), (64, 36), (64, 74)], W)
    return gap(U(a, b), [(36, 36, G + 2, G + 2)])


def g_record():
    fr = RRo(25, 32, 38, 36, 6, W - 1)
    cam = P([(66, 44), (76, 38), (76, 62), (66, 56)]).buffer(1.5)
    return U(fr, cam, C(44, 50, 6))


def g_pulse():
    fr = gap(RRo(25, 27, 50, 46, 7, W - 1), [(50, 27, G, 9)])
    line = L([(31, 52), (40, 52), (45, 40), (52, 62), (57, 48), (69, 48)], 4.5)
    return U(fr, line)


def g_pdf():
    page = RRo(31, 25, 38, 50, 5, W - 1)
    mag = U(ring(48, 48, 7.5, 4.5), L([(53.5, 53.5), (60, 60)], 5))
    return gap(U(page, mag), [(69, 34, 10, G)])


def g_camera():
    body = RRo(25, 35, 50, 34, 7, W - 1)
    top = L([(40, 35), (43, 29), (57, 29), (60, 35)], 5.5)
    return U(body, top, ring(50, 52, 8.5, 5))


def g_terminal():
    fr = RRo(25, 28, 50, 44, 7, W - 1)
    p = L([(35, 42), (43, 49), (35, 56)], 5.5)
    u = L([(48, 58), (62, 58)], 5.5)
    return U(fr, p, u)


def g_disks():
    d = gap(ring(50, 50, 21, W), [(50, 29, G, 9)])
    return U(d, C(50, 50, 5), L([(58, 62), (66, 70)], 5))


def g_restore():
    a = A(50, 50, 20, 200, 500, W)
    head = P([(25, 36), (37, 38), (28, 47)]).buffer(1)
    hand = U(L([(50, 40), (50, 51), (57, 55)], 5))
    return U(a, head, hand)


def g_update():
    r = gap(ring(50, 50, 22, W), [(50, 72, G, 9)])
    ar = U(L([(50, 62), (50, 39)], W - 1), L([(40, 47), (50, 37), (60, 47)], W - 1))
    return U(r, ar)


def g_sliders():
    s = U(L([(28, 38), (72, 38)], 4.5), L([(28, 62), (72, 62)], 4.5))
    k = U(C(41, 38, 7), C(59, 62, 7))
    return U(s, k).difference(U(C(41, 38, 3), C(59, 62, 3)))


def g_bluetooth():
    return L([(39, 39), (61, 59), (50, 70), (50, 30), (61, 41), (39, 61)], W - 1)


def g_wifi():
    a1 = A(50, 66, 30, 225, 315, W - 1)
    a2 = A(50, 66, 18, 225, 315, W - 1)
    return U(a1, a2, C(50, 64, 5))


def g_speaker():
    sp = P([(28, 43), (38, 43), (50, 33), (50, 67), (38, 57), (28, 57)]).buffer(2.5, join_style='round')
    w = U(A(50, 50, 10, -45, 45, 5), A(50, 50, 19, -45, 45, 5))
    return U(sp, w)


def g_printer():
    body = RRo(25, 40, 50, 24, 6, W - 1)
    paper_t = L([(36, 40), (36, 28), (64, 28), (64, 40)], 5)
    paper_b = RRo(36, 56, 28, 16, 2, 5)
    return U(body.difference(box(34, 54, 66, 66)), paper_t, paper_b)


def g_archive():
    b = RRo(27, 35, 46, 36, 5, W - 1)
    lid = L([(25, 32), (75, 32)], W)
    zip_ = U(*[L([(50, y), (50, y + 3)], 5) for y in (42, 50, 58)])
    return U(b, lid, zip_)


def g_clipboard():
    b = RRo(30, 30, 40, 44, 6, W - 1)
    clip = RR(40, 24, 20, 11, 4)
    return U(b.difference(box(38, 26, 62, 36)), clip, L([(39, 50), (61, 50)], 4.5), L([(39, 60), (54, 60)], 4.5))


def g_palette():
    p = A(50, 50, 21, 0, 300, W)
    dots = U(C(41, 41, 4), C(52, 37, 4), C(60, 46, 4))
    return U(p, dots, C(62, 58, 6))


def g_monitor_sm():
    return U(RRo(26, 30, 48, 32, 5, W - 1), L([(42, 70), (58, 70)], W - 1))


def g_keyboard():
    fr = RRo(24, 34, 52, 32, 6, W - 1)
    k = U(*[RR(x, 43, 5, 5, 1.5) for x in (32, 41, 50, 59)], RR(35, 53, 30, 5, 1.5))
    return U(fr, k)


def g_mouse():
    m = RRo(37, 26, 26, 48, 13, W - 1)
    return U(m, L([(50, 33), (50, 41)], 4.5))


def g_battery():
    b = RRo(24, 36, 46, 28, 6, W - 1)
    t = RR(72, 44, 5, 12, 2)
    bolt = P([(49, 40), (40, 52), (48, 52), (45, 61), (56, 48), (48, 48)])
    return U(b, t, bolt)


def g_bell():
    body = U(A(50, 46, 14, 180, 360, W - 1), L([(36, 46), (36, 58)], W - 1), L([(64, 46), (64, 58)], W - 1),
             L([(30, 60), (70, 60)], W - 1))
    return U(body, C(50, 68, 4.5), L([(50, 28), (50, 32)], 5))


def g_session():
    a = A(50, 52, 19, -60, 240, W)
    return U(a, L([(50, 29), (50, 48)], W))


def g_star():
    pts = []
    for i in range(10):
        r = 22 if i % 2 == 0 else 9.5
        a = math.radians(-90 + i * 36)
        pts.append((50 + r * math.cos(a), 52 + r * math.sin(a)))
    return P(pts).buffer(1.6, join_style='round')


def g_person():
    return U(ring(50, 41, 8.5, W - 1), A(50, 73, 17, 190, 350, W - 1))


def g_workspaces():
    return U(RR(27, 27, 19, 19, 5), RRo(56, 29, 15, 15, 4, 4.5), RRo(29, 56, 15, 15, 4, 4.5), RR(54, 54, 19, 19, 5))


def g_panel():
    fr = RRo(25, 30, 50, 40, 6, W - 1)
    return U(fr, L([(30, 60), (70, 60)], 4.5, True), C(38, 50, 0.01))


def g_window():
    fr = RRo(25, 28, 50, 44, 6, W - 1)
    bar = L([(29, 40), (71, 40)], 4.5, True)
    return U(fr, bar, C(64, 34, 2.4))


def g_window_tweak():
    return U(g_window().difference(box(40, 50, 80, 80)), L([(50, 64), (72, 64)], 4.5), C(58, 64, 5))


def g_color():
    return U(ring(43, 44, 11, 4.5), ring(57, 44, 11, 4.5), ring(50, 56, 11, 4.5))


def g_braces():
    l = L([(44, 28), (37, 30), (37, 46), (31, 50), (37, 54), (37, 70), (44, 72)], 5.5)
    r = affinity.scale(l, -1, 1, origin=(50, 50))
    return U(l, r)


def g_sparkle():
    def sp(cx, cy, r):
        return P([(cx, cy - r), (cx + r * .28, cy - r * .28), (cx + r, cy), (cx + r * .28, cy + r * .28),
                  (cx, cy + r), (cx - r * .28, cy + r * .28), (cx - r, cy), (cx - r * .28, cy - r * .28)])
    return U(sp(45, 53, 20), sp(66, 33, 9))


def g_install():
    tray = L([(28, 58), (28, 70), (72, 70), (72, 58)], W)
    ar = U(L([(50, 28), (50, 56)], W), L([(40, 47), (50, 57), (60, 47)], W))
    return gap(U(tray, ar), [(50, 70, G, 9)])


def g_grid_dots():
    return U(*[C(34 + 16 * i, 34 + 16 * j, 5.2) for i in range(3) for j in range(3)])


def g_search():
    return U(ring(45, 45, 14, W), L([(55, 55), (68, 68)], W))


def g_key():
    return U(ring(38, 50, 11, W - 1), L([(49, 50), (72, 50)], W - 1), L([(64, 50), (64, 59)], W - 1), L([(71, 50), (71, 57)], W - 1))


def g_trash():
    can = L([(34, 38), (37, 72), (63, 72), (66, 38)], W - 1)
    lid = U(L([(28, 34), (72, 34)], W - 1), L([(43, 33), (45, 27), (55, 27), (57, 33)], 5))
    ribs = U(L([(45, 46), (46, 64)], 4), L([(55, 46), (54, 64)], 4))
    return U(can, lid, ribs)


def g_mail():
    fr = RRo(25, 32, 50, 36, 6, W - 1)
    return U(fr, L([(29, 38), (50, 53), (71, 38)], 5))


def g_flask():
    return U(L([(43, 27), (43, 43), (30, 70), (70, 70), (57, 43), (57, 27)], W - 1), L([(39, 27), (61, 27)], W - 1), L([(38, 58), (62, 58)], 4))


def g_gamepad():
    b = RRo(25, 36, 50, 30, 15, W - 1)
    return U(b, L([(37, 46), (37, 56)], 4.5), L([(32, 51), (42, 51)], 4.5), C(61, 47, 3.4), C(66, 55, 3.4))


def g_wrench():
    head = ring(60, 38, 9, W).difference(affinity.rotate(box(58, 22, 75, 34), 0, origin=(60, 38)))
    return U(head, L([(53, 45), (31, 67)], W + 1))


def g_code():
    return U(L([(40, 36), (28, 50), (40, 64)], W - 1), L([(60, 36), (72, 50), (60, 64)], W - 1), L([(54, 30), (46, 70)], 5))


def g_note():
    return U(C(39, 64, 7.5), C(62, 59, 7.5), L([(45, 64), (45, 33), (68, 28), (68, 59)], 5.5), L([(45, 40), (68, 35)], 5.5))


def g_dots():
    return U(C(34, 50, 5.5), C(50, 50, 5.5), C(66, 50, 5.5))


def g_shield():
    s = P([(50, 25), (70, 32), (68, 52), (50, 74), (32, 52), (30, 32)])
    return s.buffer(0).exterior.buffer(W / 2 - .5, **CAP).union(L([(42, 50), (48, 56), (59, 43)], 5.5))


def g_logo():
    return U(L([(74, 26), (40, 26)], 14, True), A(40, 38, 12, 90, 270, 14, True).union(L([(40, 50), (40, 50.1)], 0.1)),
             L([(26, 74), (60, 74)], 14, True), A(60, 62, 12, -90, 90, 14, True))


# name -> (glyph_fn, color, accent)   (accent = small amber detail where it helps recognition)
APPS = {
    # системные приложения SAVIARDE
    'saviarde-files':       (g_folder,     'amber'),
    'saviarde-computer':    (g_computer,   'graphite'),
    'saviarde-settings':    (g_gear,       'graphite'),
    'saviarde-appcenter':   (g_apps,       'slate'),
    'saviarde-browser':     (g_browser,    'ink'),
    'saviarde-writer':      (g_doc,        'slate'),
    'saviarde-calc':        (g_sheet,      'sage'),
    'saviarde-impress':     (g_slides,     'clay'),
    'saviarde-notepad':     (g_notepad,    'sand'),
    'saviarde-calculator':  (g_calc,       'graphite'),
    'saviarde-photos':      (g_photos,     'teal'),
    'saviarde-paint':       (g_paint,      'plum'),
    'saviarde-player':      (g_play,       'plum'),
    'saviarde-snip':        (g_crop,       'teal'),
    'saviarde-recorder':    (g_record,     'clay'),
    'saviarde-taskmanager': (g_pulse,      'graphite'),
    'saviarde-pdf':         (g_pdf,        'clay'),
    'saviarde-camera':      (g_camera,     'ink'),
    'saviarde-terminal':    (g_terminal,   'graphite'),
    'saviarde-disks':       (g_disks,      'graphite'),
    'saviarde-restore':     (g_restore,    'sage'),
    'saviarde-update':      (g_update,     'amber'),
    'saviarde-sources':     (g_sliders,    'slate'),
    'saviarde-bluetooth':   (g_bluetooth,  'slate'),
    'saviarde-network':     (g_wifi,       'slate'),
    'saviarde-sound':       (g_speaker,    'plum'),
    'saviarde-printer':     (g_printer,    'sand'),
    'saviarde-archive':     (g_archive,    'sand'),
    'saviarde-clipboard':   (g_clipboard,  'sand'),
    'saviarde-appearance':  (g_palette,    'amber'),
    'saviarde-display':     (g_monitor_sm, 'slate'),
    'saviarde-keyboard':    (g_keyboard,   'graphite'),
    'saviarde-mouse':       (g_mouse,      'graphite'),
    'saviarde-power':       (g_battery,    'sage'),
    'saviarde-notifications': (g_bell,     'amber'),
    'saviarde-session':     (g_session,    'ink'),
    'saviarde-default-apps': (g_star,      'amber'),
    'saviarde-accessibility': (g_person,   'slate'),
    'saviarde-workspaces':  (g_workspaces, 'ink'),
    'saviarde-panel':       (g_panel,      'graphite'),
    'saviarde-windows':     (g_window,     'graphite'),
    'saviarde-windows-tweaks': (g_window_tweak, 'graphite'),
    'saviarde-color':       (g_color,      'plum'),
    'saviarde-editor':      (g_braces,     'graphite'),
    'saviarde-effects':     (g_sparkle,    'amber'),
    'saviarde-install':     (g_install,    'amber'),
    'saviarde-allapps':     (g_grid_dots,  'graphite'),
    'saviarde-run':         (g_search,     'graphite'),
    'saviarde-keys':        (g_key,        'sand'),
    'saviarde-mail':        (g_mail,       'slate'),
    'saviarde-vpn':         (g_shield,     'ink'),
    'saviarde-security':    (g_shield,     'sage'),
    # категории «Пуска»
    'cat-accessories':      (g_wrench,     'sand'),
    'cat-development':      (g_code,       'ink'),
    'cat-games':            (g_gamepad,    'clay'),
    'cat-graphics':         (g_paint,      'plum'),
    'cat-internet':         (g_browser,    'slate'),
    'cat-multimedia':       (g_note,       'plum'),
    'cat-office':           (g_doc,        'slate'),
    'cat-other':            (g_dots,       'graphite'),
    'cat-science':          (g_flask,      'teal'),
    'cat-system':           (g_gear,       'graphite'),
    'cat-settings':         (g_sliders,    'graphite'),
    'cat-favorites':        (g_star,       'amber'),
    'cat-recent':           (g_restore,    'ink'),
    'cat-all':              (g_grid_dots,  'graphite'),
}
